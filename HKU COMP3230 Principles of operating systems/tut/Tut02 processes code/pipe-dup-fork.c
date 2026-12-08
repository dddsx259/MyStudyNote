/* Slide 40 — build  ls | grep txt  by hand: pipe + fork + dup2 + close + exec + wait. */
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/wait.h>

int main(void) {
    int fd[2];
    if (pipe(fd) == -1) { perror("pipe"); return 1; }
    pid_t pid1 = fork();
    if (pid1 == 0) {                              /* child 1: ls */
        dup2(fd[1], STDOUT_FILENO);               /* stdout -> the pipe's write end */
        close(fd[0]);  close(fd[1]);              /* close the originals (fd 1 keeps the pipe open) */
        execlp("ls", "ls", NULL);
        perror("execlp"); _exit(1);
    }
    pid_t pid2 = fork();
    if (pid2 == 0) {                              /* child 2: grep txt */
        dup2(fd[0], STDIN_FILENO);                /* stdin <- the pipe's read end */
        close(fd[0]);  close(fd[1]);
        execlp("grep", "grep", "txt", NULL);
        perror("execlp"); _exit(1);
    }
    close(fd[0]);  close(fd[1]);                  /* parent holds NO ends, or grep never sees EOF */
    waitpid(pid1, NULL, 0);
    waitpid(pid2, NULL, 0);                       /* reap both children */
    return 0;
}
