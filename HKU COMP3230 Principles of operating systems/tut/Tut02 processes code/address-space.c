/* Slide 5 — where do variables live?  (Part 1: the address space)
 * Build: make address-space   Run: ./address-space
 * Prints the addresses of a global, a local and a heap block. Compare them:
 * text (code) is lowest, then data, then heap; the stack is near the top. */
#include <stdio.h>
#include <stdlib.h>

int g = 100;                                  /* -> data segment (initialized global) */

int main(void) {                              /* code of main() -> text segment */
    int local = 1;                            /* -> stack (main's frame) */
    int *p = malloc(4 * sizeof(int));         /* p itself on the stack; the 16 bytes -> heap */
    printf("text  (main)  @ %p\n", (void *)main);
    printf("data  (g)     @ %p\n", (void *)&g);
    printf("heap  (*p)    @ %p\n", (void *)p);
    printf("stack (local) @ %p\n", (void *)&local);
    free(p);
    return 0;
}
