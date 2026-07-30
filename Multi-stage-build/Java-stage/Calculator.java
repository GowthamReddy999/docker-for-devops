import java.util.Scanner;

public class Calculator {

    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        System.out.println("Hi Gowtham Reddy, I am a Java Calculator!");

        while (true) {

            System.out.print("Enter first number: ");
            int a = sc.nextInt();

            System.out.print("Enter operator (+ - * /): ");
            char op = sc.next().charAt(0);

            System.out.print("Enter second number: ");
            int b = sc.nextInt();

            switch (op) {
                case '+':
                    System.out.println("Result = " + (a + b));
                    break;

                case '-':
                    System.out.println("Result = " + (a - b));
                    break;

                case '*':
                    System.out.println("Result = " + (a * b));
                    break;

                case '/':
                    if (b != 0)
                        System.out.println("Result = " + (a / b));
                    else
                        System.out.println("Cannot divide by zero");
                    break;

                default:
                    System.out.println("Invalid Operator");
            }

            System.out.print("Continue? (yes/no): ");
            String ans = sc.next();

            if (ans.equalsIgnoreCase("no"))
                break;
        }

        System.out.println("Thank you!");
        sc.close();
    }
}