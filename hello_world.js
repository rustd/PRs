// JavaScript Hello World Demo
// This file demonstrates basic JavaScript concepts with a Hello World example

// Basic Hello World
console.log("Hello World!");

// Variables and data types
let message = "Hello World from JavaScript!";
const PI = 3.14159;
let isJavaScriptFun = true;

console.log(message);
console.log("PI value:", PI);
console.log("Is JavaScript fun?", isJavaScriptFun);

// Functions
function greet(name) {
    return `Hello ${name}!`;
}

console.log(greet("World"));
console.log(greet("JavaScript"));

// Arrow function
const greetArrow = (name) => `Hello ${name} from arrow function!`;
console.log(greetArrow("World"));

// Arrays
let fruits = ["Apple", "Banana", "Orange"];
console.log("Fruits:", fruits);
console.log("First fruit:", fruits[0]);

// Objects
let person = {
    name: "JavaScript",
    type: "Programming Language",
    year: 1995,
    greet: function() {
        return `Hello from ${this.name}!`;
    }
};

console.log("Person:", person);
console.log(person.greet());

// Template literals
let version = "ES6+";
console.log(`Hello World in ${version}!`);

// Conditional statements
let hour = new Date().getHours();
let timeOfDay = hour < 12 ? "morning" : "afternoon";
console.log(`Good ${timeOfDay}, World!`);

// Loops
console.log("Counting to 5:");
for (let i = 1; i <= 5; i++) {
    console.log(`${i}. Hello World!`);
}

// Array methods
let numbers = [1, 2, 3, 4, 5];
let doubled = numbers.map(num => num * 2);
console.log("Original numbers:", numbers);
console.log("Doubled numbers:", doubled);

// Promises (basic async example)
function delayedHello() {
    return new Promise((resolve) => {
        setTimeout(() => {
            resolve("Hello World after delay!");
        }, 1000);
    });
}

delayedHello().then(message => console.log(message));

// Classes (ES6+)
class Greeter {
    constructor(name) {
        this.name = name;
    }

    sayHello() {
        return `Hello ${this.name} from a class!`;
    }
}

let greeter = new Greeter("World");
console.log(greeter.sayHello());

console.log("JavaScript Hello World demo completed!");