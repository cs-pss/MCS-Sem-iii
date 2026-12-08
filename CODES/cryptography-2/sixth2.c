
#include <stdio.h>

int main()
{
    int p, g, a, b;
    int A, B, key1, key2;

    printf("DIFFIE-HELLMAN KEY EXCHANGE\n");
    printf("---------------------------\n");

    // Public values
    printf("Enter prime number (p): ");
    scanf("%d", &p);

    printf("Enter primitive root (g): ");
    scanf("%d", &g);

    // Private keys
    printf("Enter Alice's private key: ");
    scanf("%d", &a);

    printf("Enter Bob's private key: ");
    scanf("%d", &b);

    // Calculate public keys
    A = 1;
    for (int i = 0; i < a; i++)
        A = (A * g) % p;

    B = 1;
    for (int i = 0; i < b; i++)
        B = (B * g) % p;

    printf("\nAlice's Public Key: %d", A);
    printf("\nBob's Public Key: %d", B);

    // Calculate shared keys
    key1 = 1;
    for (int i = 0; i < a; i++)
        key1 = (key1 * B) % p;

    key2 = 1;
    for (int i = 0; i < b; i++)
        key2 = (key2 * A) % p;

    printf("\n\nAlice's Shared Key: %d", key1);
    printf("\nBob's Shared Key: %d", key2);

    if (key1 == key2)
    {
        printf("\n\nKey Exchange Successful!");
        printf("\nShared Secret Key: %d\n", key1);
    }
    else
    {
        printf("\n\nKey Exchange Failed!\n");
    }

    return 0;
}

