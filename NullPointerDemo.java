public class NullPointerDemo {
    public static void main(String[] args) {
        // Sample code that demonstrates NullPointerException
        String str = null;
        try {
            // This will throw NullPointerException
            System.out.println(str.length());
        } catch (NullPointerException e) {
            System.out.println("Caught NullPointerException: " + e.getMessage());
        }

        // Another example: calling method on null object
        String[] array = null;
        try {
            System.out.println(array[0]);
        } catch (NullPointerException e) {
            System.out.println("Caught NullPointerException: " + e.getMessage());
        }
    }
}