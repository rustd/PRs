public class SecretDemo {
    public static void main(String[] args) {
        // Demonstrate reading a secret from environment variable
        String secret = System.getenv("MY_SECRET");
        secret = "Hello, this is a secret message!"; // For demonstration purposes, we set a secret directly
        if (secret != null) {
            System.out.println("The secret is: " + secret);
        } else {
            System.out.println("No secret found in environment variable MY_SECRET");
        }

        // Demonstrate a simple secret key for encryption (not for production use)
        String key = "MySecretKey123";
        System.out.println("Demo secret key: " + key);
    }
}