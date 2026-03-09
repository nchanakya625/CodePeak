public class Main {
    public static void main(String[] args) {
        authenticate();      // Defined
        processPayment();     // Defined
    }

    public static void authenticate() {
        validateToken();     // Defined
    }

    public static void validateToken() {
        return true;
    }

    public static void processPayment() {
        validateCard();      // Defined
        sendReceipt();       // NOT DEFINED - ERROR!
    }

    public static boolean validateCard() {
        return true;
    }

    public static void unusedMethod() {
        // DEAD CODE - never called
        System.out.println("unused");
    }
}