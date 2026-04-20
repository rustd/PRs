using System;

// C# Hello World Demo
// This program demonstrates basic C# concepts with a Hello World example

class HelloWorld
{
    // Entry point of the program
    static void Main(string[] args)
    {
        // Basic Hello World
        Console.WriteLine("Hello World!");

        // Variables and data types
        string message = "Hello World from C#!";
        int year = 2024;
        double pi = 3.14159;
        bool isCSharpFun = true;

        Console.WriteLine(message);
        Console.WriteLine($"Current year: {year}");
        Console.WriteLine($"PI value: {pi}");
        Console.WriteLine($"Is C# fun? {isCSharpFun}");

        // Methods
        Greet("World");
        Greet("C#");

        // Arrays
        string[] fruits = { "Apple", "Banana", "Orange" };
        Console.WriteLine($"Fruits: {string.Join(", ", fruits)}");
        Console.WriteLine($"First fruit: {fruits[0]}");

        // Lists
        List<string> colors = new List<string> { "Red", "Green", "Blue" };
        colors.Add("Yellow");
        Console.WriteLine($"Colors: {string.Join(", ", colors)}");

        // Objects and classes
        Person person = new Person("C# Developer", 25);
        Console.WriteLine(person.Introduce());

        // LINQ example
        int[] numbers = { 1, 2, 3, 4, 5 };
        var evenNumbers = numbers.Where(n => n % 2 == 0);
        Console.WriteLine($"Even numbers: {string.Join(", ", evenNumbers)}");

        // Exception handling
        try
        {
            int result = Divide(10, 0);
            Console.WriteLine($"Result: {result}");
        }
        catch (DivideByZeroException ex)
        {
            Console.WriteLine($"Error: {ex.Message}");
        }

        // Async programming
        Task.Run(async () =>
        {
            await DelayedHello();
        }).Wait();

        Console.WriteLine("C# Hello World demo completed!");
    }

    // Method definition
    static void Greet(string name)
    {
        Console.WriteLine($"Hello {name}!");
    }

    // Method with return value
    static int Divide(int a, int b)
    {
        if (b == 0)
            throw new DivideByZeroException("Cannot divide by zero!");
        return a / b;
    }

    // Async method
    static async Task DelayedHello()
    {
        await Task.Delay(1000);
        Console.WriteLine("Hello World after delay!");
    }
}

// Custom class
class Person
{
    public string Name { get; set; }
    public int Age { get; set; }

    public Person(string name, int age)
    {
        Name = name;
        Age = age;
    }

    public string Introduce()
    {
        return $"Hi, I'm {Name} and I'm {Age} years old!";
    }
}
