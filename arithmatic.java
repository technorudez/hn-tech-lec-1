class r{
  public static void main(String[] args) {
      
      int i=12;
      System.out.println(i);//12
      System.out.println(i++);//12 pehle i print hoga lekin i+1 system  mai hogyahai so now i=13
      System.out.println(i);//13 
      System.out.println(++i);//14 pehle + hogya print and i=14 hogya already
      System.out.println(i);    //14

     int k=15;
     int m=26;
     int o= 78;

     int d= i++ + ++k * ++i - o--; //
     System.out.println(d);
// now let m=i++ to print krenge to m=i hi aayega fir plus plus hoga
// now let m=++i to pehe i+1 hoga fir ko assign hoga 

// int i=12 ;
// i=i+5 can also be witten as i+=5;

int x=18;
int c=78;
int p=x*=c+7;
System.out.println(p);




     
       }
}