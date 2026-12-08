import java.io.*;

public class Question1 {
    public static int remainingBalance(BufferedReader reader) throws IOException {
        int balance = Integer.parseInt(reader.readLine());
        String[] trip1 = reader.readLine().split(" ");
        String[] trip2 = reader.readLine().split(" ");
        if(balance < 1 || trip1[0].charAt(0) == 'P')return balance;
        if(!trip1[1].equals("BNB") || trip1[0].charAt(0) == 'A')return balance - Integer.parseInt(trip2[2]);
        int a = balance - (Integer.parseInt(trip2[2]) > Integer.parseInt(trip1[2]) ? (Integer.parseInt(trip2[2]) - Integer.parseInt(trip1[2])) : 0);
        return a;
    }

    public static void main(String[] args) throws IOException {
        BufferedReader reader = new BufferedReader(new InputStreamReader(System.in));
        int result = remainingBalance(reader);
        System.out.println("The remaining balance is " + result + ".");
    }
}