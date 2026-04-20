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

    private static final String[] exceptionMessages = {
        "Message 1: NullPointerException when accessing null object",
        "Message 2: Attempted to call method on null reference",
        "Message 3: Null value encountered in object operation",
        "Message 4: Dereferencing null pointer in Java",
        "Message 5: Null object access violation",
        "Message 6: Method invocation on null instance",
        "Message 7: Null reference exception occurred",
        "Message 8: Accessing field of null object",
        "Message 9: Null pointer dereference error",
        "Message 10: Object is null, cannot perform operation",
        "Message 11: NullPointerException in array access",
        "Message 12: Null array element access",
        "Message 13: String operation on null value",
        "Message 14: Null object method call",
        "Message 15: Reference is null, operation failed",
        "Message 16: Null pointer exception thrown",
        "Message 17: Accessing null object property",
        "Message 18: Null instance method invocation",
        "Message 19: Null value in object reference",
        "Message 20: Dereference of null pointer",
        "Message 21: NullPointerException in collection access",
        "Message 22: Null list element retrieval",
        "Message 23: Map access with null key",
        "Message 24: Null set operation",
        "Message 25: Iterator on null collection",
        "Message 26: NullPointerException in stream operation",
        "Message 27: Filtering null collection",
        "Message 28: Mapping null stream elements",
        "Message 29: Reducing null stream",
        "Message 30: Collecting to null container",
        "Message 31: NullPointerException in file operations",
        "Message 32: Reading from null file",
        "Message 33: Writing to null output stream",
        "Message 34: Null file path",
        "Message 35: File not found, null reference",
        "Message 36: NullPointerException in network operations",
        "Message 37: Connecting to null socket",
        "Message 38: Sending data to null connection",
        "Message 39: Null URL object",
        "Message 40: HTTP request to null endpoint",
        "Message 41: NullPointerException in database operations",
        "Message 42: Querying null database connection",
        "Message 43: Executing null prepared statement",
        "Message 44: Null result set access",
        "Message 45: Closing null database resource",
        "Message 46: NullPointerException in XML processing",
        "Message 47: Parsing null XML document",
        "Message 48: Accessing null XML element",
        "Message 49: Null XPath evaluation",
        "Message 50: XML transformation with null source",
        "Message 51: NullPointerException in JSON handling",
        "Message 52: Parsing null JSON string",
        "Message 53: Accessing null JSON object",
        "Message 54: Null JSON array iteration",
        "Message 55: Serializing null object to JSON",
        "Message 56: NullPointerException in reflection",
        "Message 57: Invoking method on null class",
        "Message 58: Accessing null field",
        "Message 59: Null constructor invocation",
        "Message 60: Reflection on null object",
        "Message 61: NullPointerException in threading",
        "Message 62: Starting null thread",
        "Message 63: Joining null thread",
        "Message 64: Null runnable execution",
        "Message 65: Synchronizing on null object",
        "Message 66: NullPointerException in GUI operations",
        "Message 67: Adding component to null container",
        "Message 68: Setting null layout manager",
        "Message 69: Null event listener",
        "Message 70: Painting null graphics context",
        "Message 71: NullPointerException in math operations",
        "Message 72: Null BigDecimal operations",
        "Message 73: Null BigInteger calculations",
        "Message 74: Null number formatting",
        "Message 75: Mathematical operation on null value",
        "Message 76: NullPointerException in date/time handling",
        "Message 77: Formatting null date",
        "Message 78: Parsing null date string",
        "Message 79: Null calendar operations",
        "Message 80: Time zone with null reference",
        "Message 81: NullPointerException in logging",
        "Message 82: Logging to null logger",
        "Message 83: Null log message",
        "Message 84: Appending to null string builder",
        "Message 85: Null logging configuration",
        "Message 86: NullPointerException in security",
        "Message 87: Null security manager",
        "Message 88: Checking permissions on null",
        "Message 89: Null principal authentication",
        "Message 90: Security context is null",
        "Message 91: NullPointerException in serialization",
        "Message 92: Serializing null object",
        "Message 93: Deserializing to null",
        "Message 94: Null object input stream",
        "Message 95: Object output to null stream",
        "Message 96: NullPointerException in utility operations",
        "Message 97: Null collections utility",
        "Message 98: Arrays operation on null"
    };
}