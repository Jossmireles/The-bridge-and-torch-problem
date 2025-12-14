#include <stdio.h>
#include <stdlib.h>

int comparar(const void *a, const void *b) {
    return (*(int*)a - *(int*)b);
}

int puente_antorcha(int tiempos[], int n) {
    qsort(tiempos, n, sizeof(int), comparar);
    int total = 0;

    while (n > 3) {
        int t1 = tiempos[0];
        int t2 = tiempos[1];
        int tn = tiempos[n - 1];
        int tn1 = tiempos[n - 2];

        int opcion1 = 2 * t2 + t1 + tn;
        int opcion2 = 2 * t1 + tn + tn1;

        if (opcion1 < opcion2) {
            printf("Cruzan %d y %d -> %d min\n", t1, t2, t2);
            printf("Regresa %d -> %d min\n", t1, t1);
            printf("Cruzan %d y %d -> %d min\n", tn1, tn, tn);
            printf("Regresa %d -> %d min\n", t2, t2);
            total += opcion1;
        } else {
            printf("Cruzan %d y %d -> %d min\n", t1, tn, tn);
            printf("Regresa %d -> %d min\n", t1, t1);
            printf("Cruzan %d y %d -> %d min\n", t1, tn1, tn1);
            printf("Regresa %d -> %d min\n", t1, t1);
            total += opcion2;
        }
        n -= 2;
    }

    if (n == 3) {
        printf("Cruzan %d y %d -> %d min\n", tiempos[0], tiempos[1], tiempos[1]);
        printf("Regresa %d -> %d min\n", tiempos[0], tiempos[0]);
        printf("Cruza %d -> %d min\n", tiempos[2], tiempos[2]);
        total += tiempos[0] + tiempos[1] + tiempos[2];
    } else if (n == 2) {
        printf("Cruzan %d y %d -> %d min\n", tiempos[0], tiempos[1], tiempos[1]);
        total += tiempos[1];
    } else if (n == 1) {
        printf("Cruza %d -> %d min\n", tiempos[0], tiempos[0]);
        total += tiempos[0];
    }

    return total;
}

int main() {
    int n;

    printf("Numero de personas: ");
    scanf("%d", &n);

    int tiempos[n];
    printf("Ingresa los tiempos:\n");
    for (int i = 0; i < n; i++) {
        scanf("%d", &tiempos[i]);
    }

    printf("\nPasos:\n");
    int resultado = puente_antorcha(tiempos, n);

    printf("\nTiempo minimo total: %d minutos\n", resultado);
    return 0;
}
