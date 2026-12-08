
public class MathPower {

	public static void main(String[] args) {
		for (int i = 5; i >= 0; i--) {
			int p = MathTheory.power(2, i);
			
			System.out.println("2 to the power of " + i + " is " + p);
		}
	}

}
