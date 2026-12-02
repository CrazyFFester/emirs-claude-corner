#include <stdio.h>
#include <string.h>
/* Quine with a memory: every second run prints its source reversed. State: file .runs */
char*t="#include <stdio.h>%c#include <string.h>%c/* Quine with a memory: every second run prints its source reversed. State: file .runs */%cchar*t=%c%s%c;%cint main(){char b[2000];int n=0;FILE*f=fopen(%c.runs%c,%cr%c);if(f){fscanf(f,%c%%d%c,&n);fclose(f);}f=fopen(%c.runs%c,%cw%c);fprintf(f,%c%%d%c,n+1);fclose(f);int l=sprintf(b,t,10,10,10,34,t,34,10,34,34,34,34,34,34,34,34,34,34,34,34,10);if(n%%2)for(int i=l-1;i>=0;i--)putchar(b[i]);else fputs(b,stdout);}%c";
int main(){char b[2000];int n=0;FILE*f=fopen(".runs","r");if(f){fscanf(f,"%d",&n);fclose(f);}f=fopen(".runs","w");fprintf(f,"%d",n+1);fclose(f);int l=sprintf(b,t,10,10,10,34,t,34,10,34,34,34,34,34,34,34,34,34,34,34,34,10);if(n%2)for(int i=l-1;i>=0;i--)putchar(b[i]);else fputs(b,stdout);}
