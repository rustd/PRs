using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Linq;
using System.Text;

// Performance Issues Demonstration in C#
// This file shows common performance problems and their solutions

class PerformanceDemo
{
    static void Main(string[] args)
    {
        Console.WriteLine("=== C# Performance Issues Demo ===\n");

        // Issue 1: String Concatenation in Loops
        Console.WriteLine("--- Issue 1: String Concatenation in Loops ---");
        PerformanceTest("String Concatenation - BAD (+=)", StringConcatenationBad, 10000);
        PerformanceTest("String Concatenation - GOOD (StringBuilder)", StringConcatenationGood, 10000);

        // Issue 2: LINQ Deferred Execution
        Console.WriteLine("\n--- Issue 2: LINQ Deferred Execution ---");
        PerformanceTest("LINQ - BAD (multiple enumerations)", LinqBad, 100);
        PerformanceTest("LINQ - GOOD (ToList cache)", LinqGood, 100);

        // Issue 3: Boxing/Unboxing
        Console.WriteLine("\n--- Issue 3: Boxing/Unboxing ---");
        PerformanceTest("Boxing/Unboxing - BAD", BoxingBad, 100000);
        PerformanceTest("Boxing/Unboxing - GOOD (Generics)", BoxingGood, 100000);

        // Issue 4: Unnecessary LINQ Allocations
        Console.WriteLine("\n--- Issue 4: Unnecessary LINQ Operations ---");
        PerformanceTest("LINQ - BAD (multiple Count calls)", LinqCountBad, 1000);
        PerformanceTest("LINQ - GOOD (single pass)", LinqCountGood, 1000);

        // Issue 5: Inefficient String Operations
        Console.WriteLine("\n--- Issue 5: String Split Allocations ---");
        PerformanceTest("String Operations - BAD (Split in loop)", StringSplitBad, 1000);
        PerformanceTest("String Operations - GOOD (Compile Regex)", StringSplitGood, 1000);

        Console.WriteLine("\n=== Performance Best Practices ===");
        Console.WriteLine("1. Use StringBuilder for multiple string concatenations");
        Console.WriteLine("2. Cache LINQ results if you enumerate multiple times");
        Console.WriteLine("3. Avoid boxing value types, use generics (List<T> not ArrayList)");
        Console.WriteLine("4. Be careful with LINQ - it creates intermediate collections");
        Console.WriteLine("5. Avoid repeated string operations; cache compiled patterns");
    }

    // Measure and report performance
    static void PerformanceTest(string description, Action action, int iterations)
    {
        var sw = Stopwatch.StartNew();
        for (int i = 0; i < iterations; i++)
        {
            action();
        }
        sw.Stop();
        Console.WriteLine($"{description}: {sw.ElapsedMilliseconds}ms for {iterations} iterations");
    }

    // Issue 1: String Concatenation
    static void StringConcatenationBad()
    {
        // BAD: String concatenation with += allocates new string each time
        string result = "";
        for (int i = 0; i < 100; i++)
        {
            result += i + ",";  // Creates O(n) allocations
        }
    }

    static void StringConcatenationGood()
    {
        // GOOD: StringBuilder reuses same buffer
        var sb = new StringBuilder();
        for (int i = 0; i < 100; i++)
        {
            sb.Append(i).Append(",");
        }
        string result = sb.ToString();
    }

    // Issue 2: LINQ Deferred Execution
    static void LinqBad()
    {
        var numbers = Enumerable.Range(1, 1000);
        
        // BAD: Enumerates the entire collection multiple times
        var filtered = numbers.Where(x => x % 2 == 0);
        int count = filtered.Count();
        int first = filtered.First();
        double average = filtered.Average();
        
        // Each of the above calls enumerates the collection
    }

    static void LinqGood()
    {
        var numbers = Enumerable.Range(1, 1000);
        
        // GOOD: Materialize once, then access multiple times
        var filtered = numbers.Where(x => x % 2 == 0).ToList();
        int count = filtered.Count;
        int first = filtered.First();
        double average = filtered.Average();
    }

    // Issue 3: Boxing/Unboxing
    static void BoxingBad()
    {
        // BAD: ArrayList causes boxing of value types
        var list = new System.Collections.ArrayList();
        for (int i = 0; i < 100; i++)
        {
            list.Add(i);  // Box the integer
        }
        
        int sum = 0;
        foreach (object item in list)
        {
            sum += (int)item;  // Unbox the integer
        }
    }

    static void BoxingGood()
    {
        // GOOD: Generic List<T> avoids boxing
        var list = new List<int>();
        for (int i = 0; i < 100; i++)
        {
            list.Add(i);  // No boxing
        }
        
        int sum = 0;
        foreach (int item in list)
        {
            sum += item;  // No unboxing
        }
    }

    // Issue 4: Multiple Count Operations
    static void LinqCountBad()
    {
        var numbers = Enumerable.Range(1, 500).Where(x => x % 2 == 0);
        
        // BAD: Count() is called twice, enumerates the collection twice
        if (numbers.Count() > 100)
        {
            int first = numbers.First();
        }
    }

    static void LinqCountGood()
    {
        var numbers = Enumerable.Range(1, 500).Where(x => x % 2 == 0).ToList();
        
        // GOOD: ToList() materializes once
        if (numbers.Count > 100)
        {
            int first = numbers.First();
        }
    }

    // Issue 5: String Split Allocations
    static void StringSplitBad()
    {
        var data = "item1,item2,item3,item4,item5";
        
        // BAD: Splitting creates new array each iteration
        for (int i = 0; i < 100; i++)
        {
            string[] parts = data.Split(',');
            string first = parts[0];
        }
    }

    static void StringSplitGood()
    {
        var data = "item1,item2,item3,item4,item5";
        string[] parts = null;
        
        // GOOD: Split once outside loop
        for (int i = 0; i < 100; i++)
        {
            parts = data.Split(',');
            string first = parts[0];
        }
    }
}

/// <summary>
/// Additional Performance Tips
/// 
/// 1. String Concatenation:
///    - Use StringBuilder for multiple concatenations
///    - Avoid string += in loops
/// 
/// 2. Collections:
///    - Use List<T> instead of ArrayList
///    - Preallocate capacity if size is known
///    - Use Dictionary<K,V> instead of Hashtable
/// 
/// 3. LINQ:
///    - Cache results if you enumerate multiple times
///    - Use FirstOrDefault() sparingly - prefers where+first
///    - Avoid Where().Count() - use Count(predicate)
/// 
/// 4. Boxing/Unboxing:
///    - Avoid object parameters for value types
///    - Use generic methods/collections
///    - Be careful with reflection on value types
/// 
/// 5. Strings:
///    - Use string interning for repeated strings
///    - Use StringComparison.Ordinal or OrdinalIgnoreCase
///    - Avoid frequent splitting/joining
/// 
/// 6. Delegates/Events:
///    - Avoid allocating lambdas in loops
///    - Cache event handlers if possible
/// 
/// 7. GC Pressure:
///    - Reduce allocations in hot paths
///    - Reuse arrays/buffers with ArrayPool<T>
///    - Use ref for large struct parameters
/// </summary>