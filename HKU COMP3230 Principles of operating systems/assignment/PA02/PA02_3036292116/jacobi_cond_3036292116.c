/*
 * File: jacobi_cond_3036292116.c
 * Name: Dai Yuxuan
 * Student Number: 3036292116
 * Development platform: MacBook Air (Mac16,12), Apple M4
 *     (4 performance cores + 6 efficiency cores), 16 GB, macOS.
 *     POSIX threads / mutex / condition variables. The grading build is
 *     gcc on workbench2; per-thread CPU time there is getrusage(RUSAGE_THREAD).
 * Remark: Completed. Interior rows are split into contiguous blocks, one
 *     block per worker. After every Jacobi sweep the workers wait. The
 *     master reduces the global max |w-u|, swaps u and w, then broadcasts
 *     continue or stop. On stop each worker records its CPU time and
 *     returns; the master joins every worker before it prints.
 *
 * Compile on workbench2:
 *     gcc -O3 -o jacobi_cond jacobi_cond_3036292116.c -pthread -lm
 *
 * Run:
 *     ./jacobi_cond [rows cols threads]     (default 200 200 2)
 */

#define _GNU_SOURCE

#include <stdlib.h>
#include <stdio.h>
#include <math.h>
#include <limits.h>              /* For timing */
#include <sys/time.h>            /* For timing */
#include <sys/resource.h>
#include <string.h>
#include <pthread.h>
#include <stdbool.h>
#include <semaphore.h>
#include <errno.h>

#ifdef __APPLE__
#include <mach/mach.h>
#endif


/****************Global****************************/

#define MAX(a,b) ((a)>(b)?(a):(b))
#define EPSILON 0.001            /* Termination condition */

char filename[PATH_MAX];                  /* File name of output file */

/* Grid size */
int M = 200;                     /* Number of rows */
int N = 200;                     /* Number of cols */
long max_its = 1000000;          /* Maximum iterations, a safe bound to avoid infinite loop */
double final_diff;               /* Temperature difference between iterations at the end */

/* Thread count */
int thr_count = 2;

/* shared variables between threads */
/*************************************************************/
double** u;                   /* Previous temperatures */
double** w;                   /* New temperatures */

/*
 * Barrier state. The mutex guards arrived / epoch / stop only.
 * The Jacobi loops do not run while holding it.
 *
 * arrived  -- workers that have finished the current sweep
 * epoch    -- how many continue-decisions the master has published
 * stop     -- master has decided that this sweep was the last one
 *
 * cv_master: last worker signals; master waits until arrived == thr_count.
 * cv_worker: master broadcasts; each worker waits until epoch advances or stop is set.
 *
 * The predicates are re-checked in while loops (Mesa semantics). A signal
 * is only a wake-up. A worker may finish before the master has started
 * waiting, and a broadcast may be delivered early; the counters still
 * describe the real state.
 */
static pthread_mutex_t mtx = PTHREAD_MUTEX_INITIALIZER;
static pthread_cond_t cv_master = PTHREAD_COND_INITIALIZER;
static pthread_cond_t cv_worker = PTHREAD_COND_INITIALIZER;
static int arrived = 0;
static int epoch = 0;
static bool stop = false;

/* Inclusive-exclusive interior row range of each worker: [row_lo, row_hi). */
static int *row_lo = NULL;
static int *row_hi = NULL;

/*
 * One slot per worker, padded to 128 bytes. The diff itself is written
 * only once per iteration; the pad keeps those writes off one cache line
 * when many workers finish together. The grid traffic dominates runtime.
 */
typedef struct {
    double diff;
    char pad[128 - sizeof(double)];
} partial_slot;
static partial_slot *partial = NULL;

/* Filled by the worker on the way out, read by the master after join. */
static double *worker_user = NULL;
static double *worker_sys = NULL;

/**************************************************************/

/* CPU time of the calling thread, in seconds. */
static void current_thread_cpu(double *user_sec, double *sys_sec)
{
#if defined(RUSAGE_THREAD)
    /* Linux / workbench2. _GNU_SOURCE exposes RUSAGE_THREAD. */
    struct rusage ru;
    if (getrusage(RUSAGE_THREAD, &ru) != 0) {
        perror("getrusage(RUSAGE_THREAD)");
        *user_sec = 0.0;
        *sys_sec = 0.0;
        return;
    }
    *user_sec = (double)ru.ru_utime.tv_sec + (double)ru.ru_utime.tv_usec / 1000000.0;
    *sys_sec  = (double)ru.ru_stime.tv_sec + (double)ru.ru_stime.tv_usec / 1000000.0;
#elif defined(__APPLE__)
    /*
     * macOS headers have no RUSAGE_THREAD. thread_info on the calling
     * Mach thread is the same quantity, so this file can be timed locally.
     * workbench2 does not compile this branch.
     */
    thread_basic_info_data_t info;
    mach_msg_type_number_t count = THREAD_BASIC_INFO_COUNT;
    mach_port_t self = mach_thread_self();
    kern_return_t kr = thread_info(self, THREAD_BASIC_INFO,
                                    (thread_info_t)&info, &count);
    mach_port_deallocate(mach_task_self(), self);
    if (kr != KERN_SUCCESS) {
        fprintf(stderr, "thread_info failed: %d\n", kr);
        *user_sec = 0.0;
        *sys_sec = 0.0;
        return;
    }
    *user_sec = (double)info.user_time.seconds
              + (double)info.user_time.microseconds / 1000000.0;
    *sys_sec  = (double)info.system_time.seconds
              + (double)info.system_time.microseconds / 1000000.0;
#else
    struct rusage ru;
    getrusage(RUSAGE_SELF, &ru);
    *user_sec = (double)ru.ru_utime.tv_sec + (double)ru.ru_utime.tv_usec / 1000000.0;
    *sys_sec  = (double)ru.ru_stime.tv_sec + (double)ru.ru_stime.tv_usec / 1000000.0;
#endif
}

/* Split interior rows [1, M-2] into thr_count contiguous blocks. */
static void assign_rows(void)
{
    int interior = M - 2;
    int base;
    int extra;
    int next;
    int t;

    if (interior < 0)
        interior = 0;
    base = interior / thr_count;
    extra = interior % thr_count;     /* first `extra` workers get one more row */
    next = 1;
    for (t = 0; t < thr_count; t++) {
        int rows = base + (t < extra ? 1 : 0);
        row_lo[t] = next;
        row_hi[t] = next + rows;      /* exclusive; may equal row_lo if no rows left */
        next += rows;
    }
}

int main (int argc, char *argv[])
{
   int      its;                 /* Iterations to converge */
   double   elapsed;             /* Execution time */
   struct timeval stime, etime;  /* Start and end times */
   struct rusage usage;

   void allocate_2d_array (int, int, double ***);
   void initialize_array (double ***);
   void print_solution (char *, double **);
   int  find_steady_state (void);

   /* For convenience of other problem size testing */
   if ((argc == 1) || (argc == 4)) {
      if (argc == 4) {
         M = atoi(argv[1]);
         N = atoi(argv[2]);
         thr_count = atoi(argv[3]);
      } // Otherwise use default grid and thread size
   } else {
     printf("Usage: %s [ <rows> <cols> <threads ]>\n", argv[0]);
     exit(-1);
   }

   if (M < 1 || N < 1 || thr_count < 1) {
      fprintf(stderr, "rows, cols, and threads must be positive\n");
      exit(-1);
   }

   printf("Problem size: M=%d, N=%d\nThread count: T=%d\n", M, N, thr_count);

   /* Create the output file */
   snprintf(filename, sizeof(filename), "%s_%d_%d_%d.dat", argv[0], M, N, thr_count);

   allocate_2d_array (M, N, &u);
   allocate_2d_array (M, N, &w);
   initialize_array (&u);
   initialize_array (&w);

   gettimeofday (&stime, NULL);
   its = find_steady_state();
   gettimeofday (&etime, NULL);

   elapsed = ((etime.tv_sec*1000000+etime.tv_usec)-(stime.tv_sec*1000000+stime.tv_usec))/1000000.0;

   printf("%s after %d iterations with error: %.6f.\n",
      final_diff <= EPSILON ? "Converged" : "Iteration limit reached", its, final_diff);
   printf("Elapsed time = %.4f sec.\n", elapsed);

   /* get the resource usage of the whole process */
   getrusage(RUSAGE_SELF, &usage);
   printf("Program completed - user: %.4f s, system: %.4f s\n",
      (usage.ru_utime.tv_sec + usage.ru_utime.tv_usec/1000000.0),
    (usage.ru_stime.tv_sec + usage.ru_stime.tv_usec/1000000.0));
   printf("no. of context switches: vol %ld, invol %ld\n\n",
  		  usage.ru_nvcsw, usage.ru_nivcsw);

   print_solution (filename, u);
}

/* Allocate two-dimensional array. */
void allocate_2d_array (int r, int c, double ***a)
{
   double *storage;
   int     i;
   storage = (double *) malloc (r * c * sizeof(double));
   *a = (double **) malloc (r * sizeof(double *));
   for (i = 0; i < r; i++)
      (*a)[i] = &storage[i * c];
}

/* Set initial and boundary conditions */
void initialize_array (double ***u)
{
   int i, j;

   /* Set initial values and boundary conditions */
   for (i = 0; i < M; i++) {
      for (j = 0; j < N; j++)
         (*u)[i][j] = 25.0;      /* Room temperature */
      (*u)[i][0] = 0.0;
      (*u)[i][N-1] = 0.0;
   }

   for (j = 0; j < N; j++) {
      (*u)[0][j] = 0.0;
      (*u)[M-1][j] = 1000.0;     /* Heat source */
   }
}

/* Print solution to standard output or a file */
void print_solution (char *filename, double **u)
{
   int i, j;
   char sep;
   FILE *outfile;

   if (!filename) { /* if no filename specified, print on screen */
      sep = '\t';   /* tab added for easier view */
      outfile = stdout;
   } else {
      sep = '\n';   /* for gnuplot format */
      outfile = fopen(filename,"w");
      if (outfile == NULL) {
         printf("Can't open output file.");
         exit(-1);
      }
   }

   /* Print the solution array */
   for (i = 0; i < M; i++) {
      for (j = 0; j < N; j++)
         fprintf (outfile, "%6.2f%c", u[i][j], sep);
      fprintf(outfile, "\n"); /* Empty line for gnuplot */
   }
   if (outfile != stdout)
      fclose(outfile);

}

/*
 * Worker. id is the index the master printed as "Thread id".
 * The thread computes, then waits. It never starts the next sweep, and
 * never exits, until the master has swapped the grids and broadcast.
 */
void *thr_func(void *arg)
{
    int id = (int)(long)arg;
    int my_epoch = 0;
    int lo = row_lo[id];
    int hi = row_hi[id];

    for (;;) {
        double diff = 0.0;
        int i, j;

        /*
         * Same update as jacobi_seq.c, restricted to this worker's rows.
         * Reads come from u (the previous sweep). Writes go only to w.
         * Neighbouring rows may belong to another worker; Jacobi only
         * reads their old values, so those reads do not race with that
         * worker's writes into w.
         * Boundary rows 0 and M-1 are not in any range.
         */
        for (i = lo; i < hi; i++) {
            for (j = 1; j < N - 1; j++) {
                double v = 0.25 * (u[i - 1][j] + u[i + 1][j]
                                   + u[i][j - 1] + u[i][j + 1]);
                double d = fabs(v - u[i][j]);
                w[i][j] = v;
                if (d > diff)
                    diff = d;
            }
        }
        partial[id].diff = diff;

        pthread_mutex_lock(&mtx);
        arrived++;
        if (arrived == thr_count)
            pthread_cond_signal(&cv_master);
        while (epoch == my_epoch && !stop)
            pthread_cond_wait(&cv_worker, &mtx);
        if (stop) {
            pthread_mutex_unlock(&mtx);
            /* Spec: sample CPU time once the thread knows it must exit. */
            current_thread_cpu(&worker_user[id], &worker_sys[id]);
            return NULL;
        }
        my_epoch = epoch;
        pthread_mutex_unlock(&mtx);
    }
    return NULL;
}

int find_steady_state (void)
{
    pthread_t *tids;
    int t;
    int its;
    double diff;
    double master_user, master_sys;

    row_lo = (int *)calloc((size_t)thr_count, sizeof(int));
    row_hi = (int *)calloc((size_t)thr_count, sizeof(int));
    partial = (partial_slot *)calloc((size_t)thr_count, sizeof(partial_slot));
    worker_user = (double *)calloc((size_t)thr_count, sizeof(double));
    worker_sys = (double *)calloc((size_t)thr_count, sizeof(double));
    tids = (pthread_t *)calloc((size_t)thr_count, sizeof(pthread_t));
    if (!row_lo || !row_hi || !partial || !worker_user || !worker_sys || !tids) {
        fprintf(stderr, "out of memory\n");
        exit(1);
    }
    assign_rows();

    for (t = 0; t < thr_count; t++) {
        int rc = pthread_create(&tids[t], NULL, thr_func, (void *)(long)t);
        if (rc != 0) {
            fprintf(stderr, "pthread_create: %s\n", strerror(rc));
            pthread_mutex_lock(&mtx);
            stop = true;
            pthread_cond_broadcast(&cv_worker);
            pthread_mutex_unlock(&mtx);
            while (--t >= 0)
                pthread_join(tids[t], NULL);
            exit(1);
        }
    }

    diff = 0.0;
    for (its = 1; its <= max_its; its++) {
        double **temp;

        /* Block until every worker has stored its local max and is waiting. */
        pthread_mutex_lock(&mtx);
        while (arrived < thr_count)
            pthread_cond_wait(&cv_master, &mtx);
        pthread_mutex_unlock(&mtx);

        /*
         * Workers are inside cond_wait, so partial[] and w are stable.
         * Global diff is the max over workers, not the diff of one block.
         */
        diff = 0.0;
        for (t = 0; t < thr_count; t++)
            diff = MAX(diff, partial[t].diff);

        /* Pointer swap, same as jacobi_seq.c. Latest field is then in u. */
        temp = u;
        u = w;
        w = temp;

        pthread_mutex_lock(&mtx);
        if (diff <= EPSILON || its == max_its) {
            stop = true;
        } else {
            arrived = 0;
            epoch++;
        }
        pthread_cond_broadcast(&cv_worker);
        pthread_mutex_unlock(&mtx);

        if (stop)
            break;
    }

    final_diff = diff;

    /* Join first, then print. A worker's times are stored before it returns. */
    for (t = 0; t < thr_count; t++)
        pthread_join(tids[t], NULL);

    for (t = 0; t < thr_count; t++) {
        printf("Thread %d has completed - user: %.4f s, system: %.4f s\n",
               t, worker_user[t], worker_sys[t]);
    }

    current_thread_cpu(&master_user, &master_sys);
    printf("find_steady_state - user: %.4f s, system: %.4f s\n",
           master_user, master_sys);

    free(tids);
    free(row_lo);
    free(row_hi);
    free(partial);
    free(worker_user);
    free(worker_sys);
    row_lo = row_hi = NULL;
    partial = NULL;
    worker_user = worker_sys = NULL;

    return its > max_its ? (int)max_its : its;
}
