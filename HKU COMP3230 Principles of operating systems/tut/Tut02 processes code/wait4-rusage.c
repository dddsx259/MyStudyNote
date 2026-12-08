/* Slide 24 — wait4() = waitpid() + struct rusage (CPU time, page faults, ...). */
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/wait.h>
#include <sys/resource.h>

int main(void) {
    pid_t pid = fork();
    if (pid == 0) {                                       /* child: burn some CPU */
        volatile long i = 0;
        while (++i < 300000000L) ;
        exit(0);
    }
    int st;  struct rusage ru;
    wait4(pid, &st, 0, &ru);                              /* like waitpid(pid, &st, 0), plus usage */
    double u = ru.ru_utime.tv_sec + ru.ru_utime.tv_usec / 1e6;
    double s = ru.ru_stime.tv_sec + ru.ru_stime.tv_usec / 1e6;
    printf("child %d: user %.3f s, system %.3f s, minor faults %ld, major faults %ld\n",
           pid, u, s, ru.ru_minflt, ru.ru_majflt);
    return 0;
}
