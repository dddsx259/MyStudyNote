/* Slide 24 — waitid() in non-blocking mode, WITHOUT reaping (WNOWAIT).
 * The Assignment's `watch` needs exactly this: notice that the child has exited,
 * still read /proc/<pid>/stat (state Z), and only then reap it. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <sys/wait.h>

int main(void) {
    pid_t pid = fork();
    if (pid == 0) { sleep(1); exit(5); }
    siginfo_t info;
    for (;;) {
        memset(&info, 0, sizeof info);                    /* si_pid stays 0 if nothing happened */
        waitid(P_PID, pid, &info, WEXITED | WNOHANG | WNOWAIT);
        if (info.si_pid != 0) break;                      /* child has exited (still a zombie) */
        printf("still running...\n");
        usleep(500000);
    }
    char path[64], line[512];
    snprintf(path, sizeof path, "/proc/%d/stat", pid);
    FILE *f = fopen(path, "r");                           /* works: the zombie is still there */
    if (f && fgets(line, sizeof line, f)) {
        char *p = strrchr(line, ')');
        printf("zombie state = %c   (from /proc)\n", p[2]);
    }
    if (f) fclose(f);
    int st;
    waitpid(pid, &st, 0);                                 /* now reap it */
    printf("reaped: exit code %d (si_status was %d)\n", WEXITSTATUS(st), info.si_status);
    return 0;
}
