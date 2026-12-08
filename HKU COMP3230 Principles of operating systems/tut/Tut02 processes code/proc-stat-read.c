/* Slide 25 — read a process's live statistics from /proc/<pid>/stat.
 * Usage: ./proc-stat-read [pid]   (default: itself)
 * Fields (1-based, man 5 proc): 3 state, 10 minflt, 12 majflt, 14 utime, 15 stime, 23 vsize, 39 processor. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

int main(int argc, char *argv[]) {
    int pid = argc > 1 ? atoi(argv[1]) : getpid();
    char path[64], buf[1024];
    snprintf(path, sizeof path, "/proc/%d/stat", pid);
    FILE *f = fopen(path, "r");
    if (!f) { perror(path); return 1; }
    if (!fgets(buf, sizeof buf, f)) { fclose(f); return 1; }
    fclose(f);

    char *p = strrchr(buf, ')') + 2;              /* skip "pid (comm) " — comm may contain spaces! */
    char state;  unsigned long minflt, majflt, utime, stime, vsize;  int processor;
    /* fields 3..: state ppid pgrp session tty tpgid flags minflt cminflt majflt cmajflt utime stime
                   cutime cstime priority nice num_threads itrealvalue starttime vsize rss rsslim
                   startcode endcode startstack kstkesp kstkeip signal blocked sigignore sigcatch
                   wchan nswap cnswap exit_signal processor ... */
    sscanf(p, "%c %*d %*d %*d %*d %*d %*u %lu %*u %lu %*u %lu %lu"       /* 3..15 */
              " %*d %*d %*d %*d %*d %*d %*u %lu %*d %*u"                    /* 16..25 */
              " %*u %*u %*u %*u %*u %*u %*u %*u %*u %*u %*u %*u %*d %d",    /* 26..39 */
           &state, &minflt, &majflt, &utime, &stime, &vsize, &processor);

    long tck = sysconf(_SC_CLK_TCK);              /* clock ticks per second (usually 100) */
    printf("STATE CPUID UTIME STIME VSIZE MINFLT MAJFLT\n");
    printf("%c %d %.2f %.2f %lu %lu %lu\n", state, processor,
           (double)utime / tck, (double)stime / tck, vsize, minflt, majflt);
    return 0;
}
