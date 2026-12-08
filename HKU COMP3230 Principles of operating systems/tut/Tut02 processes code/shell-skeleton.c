/* Slide 30 / 45 — the fork–exec–wait loop that every shell is built on.
 * A tiny but working shell: prompt, tokenize, built-in exit, run a command, report signals.
 * (No pipes, no watch: those are your job in the Assignment.) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <errno.h>
#include <signal.h>
#include <unistd.h>
#include <sys/wait.h>

#define MAXLINE 1024
#define MAXARGS 32

static void on_sigint(int sig) {                 /* the shell must survive Ctrl-C */
    write(STDOUT_FILENO, "\n## mini >> ", 12);   /* async-signal-safe */
}

int main(void) {
    char line[MAXLINE], *argv[MAXARGS];
    struct sigaction sa = {0};
    sa.sa_handler = on_sigint;  sigemptyset(&sa.sa_mask);  sa.sa_flags = SA_RESTART;
    sigaction(SIGINT, &sa, NULL);

    for (;;) {
        printf("## mini >> ");  fflush(stdout);                  /* prompt */
        if (!fgets(line, sizeof line, stdin)) break;             /* read a line (EOF -> quit) */
        int argc = 0;                                            /* tokenize */
        for (char *t = strtok(line, " \t\n"); t && argc < MAXARGS - 1; t = strtok(NULL, " \t\n"))
            argv[argc++] = t;
        argv[argc] = NULL;
        if (argc == 0) continue;
        if (strcmp(argv[0], "exit") == 0) {                      /* built-in */
            if (argc > 1) { printf("mini: \"exit\" with other arguments!!!\n"); continue; }
            printf("mini: Terminated\n");  break;
        }
        pid_t pid = fork();
        if (pid < 0) { perror("fork"); continue; }
        if (pid == 0) {                                          /* child: the gap, then exec */
            signal(SIGINT, SIG_DFL);                             /* restore default: the child may be interrupted */
            execvp(argv[0], argv);                               /* absolute, ./relative, or $PATH */
            fprintf(stderr, "mini: '%s': %s\n", argv[0], strerror(errno));   /* only reached on failure */
            _exit(127);
        }
        int st;
        waitpid(pid, &st, 0);                                    /* parent: wait, then report */
        if (WIFSIGNALED(st))
            printf("%s: %s\n", argv[0], strsignal(WTERMSIG(st)));
    }
    return 0;
}
