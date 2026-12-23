#include <stdio.h>

int main() {
    int arr[] = {10, 10, 20, 20, 30, 30, 40, 40};
    int n = 8;
    int visited[8] = {0};

    for (int i = 0; i < n; i++) {
        if (visited[i] == 1) continue; // Pehle count ho chuke element ko skip karein

        int count = 1;
        for (int j = i + 1; j < n; j++) {
            if (arr[i] == arr[j]) {
                visited[j] = 1;
                count++;
            }
        }
        printf("%d -> %d times\n", arr[i], count);
    }
    return 0;
}
