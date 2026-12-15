
const wordElement = document.getElementById("word");
const pronounceElement = document.getElementById("pronounce");
const meaningElement = document.getElementById("meaning");
const exampleElement = document.getElementById("example");
const translationElement = document.getElementById("translation");

fetch("words.json");

//const firstWord = words[0];

//wordElement.textContent = firstWord.word;
//pronounceElement.textContent = firstWord.pronounce;
//meaningElement.textContent = firstWord.meaning;
//exampleElement.textContent = firstWord.example;
//translationElement.textContent = firstWord.translation;

console.log("JavaScript is running");

fetch("words.json")
    .then(response => response.json())
    .then(words => {

        const firstWord = words[0];

        wordElement.textContent = firstWord.word;
        pronounceElement.textContent = firstWord.pronounce;
        meaningElement.textContent = firstWord.meaning;
        exampleElement.textContent = firstWord.example;
        translationElement.textContent = firstWord.translation;
    });

