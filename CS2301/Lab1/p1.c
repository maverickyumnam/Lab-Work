#include <stdio.h>
#include <stdlib.h>
struct Node {
    int data;
    struct Node *next;
};
void display(struct Node *head){
    struct Node *temp = head;
    printf("Elements in list: ");
    while (temp!=NULL){
        printf("%d ",temp->data);
        temp = temp->next;
    }
}
void insertEnd(struct Node **head, int value){
    struct Node *temp;
    if (*head != NULL) {
        temp = *head;
        while (temp->next != NULL){
            temp = temp->next;
        }
        temp->next = malloc(sizeof(struct Node));
        temp->next->data = value;
        temp->next->next = NULL;
    }
    else {
        *head = malloc(sizeof(struct Node));
        (*head)->data = value;
        (*head)->next = NULL;
    }
}

void insertBeginning(struct Node **head, int value){
    struct Node *newNode;
    newNode = (struct Node*)malloc(sizeof(struct Node));
    newNode->data = value;
    newNode->next = *head;
    *head = newNode;
    display(*head);
}
void insertAfterKey(struct Node *head, int key, int value){
    struct Node *temp = head;
    struct Node *newNode;
    while (temp != NULL && temp->data != key){
        temp = temp->next;
    }
    if (temp == NULL){
        printf("Key not found\n");
        return;
    }
    newNode = (struct Node*)malloc(sizeof(struct Node));
    newNode->data = value;
    newNode->next = temp->next;
    temp->next = newNode;
    display(head);
}
int main() {
    struct Node *head = NULL;
    int choice, value, key;
    do {
        printf("\nSingly Linked List  \n1. Insert at end\n2. Display\n3. Insert at the Beginning\n4. Insert after Given Key\n5. Exit\n");
        printf("Enter your choice: ");
        scanf("%d",&choice);
        switch (choice) {
            case 1:
                printf("Insert at end: ");
                scanf("%d",&value);
                insertEnd(&head, value);
                break;
            case 2:
                display(head);
                break;
            case 3:
                printf("Enter value: ");
                scanf("%d",&value);
                insertBeginning(&head, value);
                break;
            case 4:
                printf("Enter key: ");
                scanf("%d",&key);
                printf("Enter value: ");
                scanf("%d",&value);
                insertAfterKey(head,key,value);
                break;
            case 5:
                printf("Program ended.\n");
                break;
        }
    } while (choice != 5);
    return 0;   
}