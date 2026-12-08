/* Slide 16 — copy-on-write: same virtual address, different values. */
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

int main(void) {
    int x = 0;
    int rc = fork();
    if (rc < 0) { fprintf(stderr, "fork failed\n"); exit(1); }
    if (rc == 0) {                                   /* child */
        printf("child:  &x=%p x=%d\n", (void *)&x, ++x);   /* 1 */
    } else {                                         /* parent */
        printf("parent: &x=%p x=%d\n", (void *)&x, --x);   /* -1 */
    }
    return 0;
}
