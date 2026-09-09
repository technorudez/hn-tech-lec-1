class r{
  public static void main(String[] args) {
      
      int i=12;
      System.out.println("i");//12 
      System.out.println("i++");//12 pehle i print hoga lekin i+1 system  mai hogyahai so now i=13
      System.out.println("i");//13 
      System.out.println("++i");//14 pehle + hogya print and i=14 hogya already
      System.out.println("i");    //14

      int k=15;
     int m=26;
     int o= 78;

     int d= i++ + ++k * ++i - o--; //i++ ka mtlb hi he i=i+1 to alag se fnc nai likhnge apne aap save hoa new i
     //new i is 14 now i++ is 14 only but again new i becomes 15, 
     //++k o 16, now 15+1 is 16 so 16*16, now o-- is 78 only but new value becomes 77
     

     
       }
}