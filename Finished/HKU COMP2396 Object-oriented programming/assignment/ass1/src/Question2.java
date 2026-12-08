import java.io.*;

public class Question2 {
    public static int minimumTime(BufferedReader reader) throws IOException {
        int dpTM, dpCP, temp;
        int n = Integer.parseInt(reader.readLine())+1;
        int sw = Integer.parseInt(reader.readLine());
        String[] line = reader.readLine().split(" ");
        int[] TMR = new int[n];
        for(int i = 0; i < n; i++){
            TMR[i] = Integer.parseInt(line[i]);
        }
        line = reader.readLine().split(" ");
        int[] CPR = new int[n];
        for(int i = 0; i < n; i++){
            CPR[i] = Integer.parseInt(line[i]);
        }

        dpTM = TMR[0];
        dpCP = CPR[0];
        for(int i=1; i < n; i++){
            temp = dpTM;
            dpTM = Math.min(
                    TMR[i] + Math.min(
                            dpTM,
                            dpCP + sw
                    ),
                    CPR[i] + Math.min(
                            dpCP + sw,
                            dpTM + sw + sw
                    )
            );
            dpCP = Math.min(
                    TMR[i] + Math.min(
                            temp + sw,
                            dpCP + sw + sw
                    ),
                    CPR[i] + Math.min(
                            dpCP,
                            temp + sw
                    )
            );
        }
        return Math.min(dpTM, dpCP);
    }

	public static void main(String[] args) throws IOException {
        BufferedReader reader = new BufferedReader(new InputStreamReader(System.in));
        int result = minimumTime(reader);
        System.out.println("The minimum time needed is " + result + ".");
	}
}