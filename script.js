
const wordElement = document.getElementById("word");
const pronounceElement = document.getElementById("pronounce");
const meaningElement = document.getElementById("meaning");
const exampleElement = document.getElementById("example");
const translationElement = document.getElementById("translation");

console.log("JavaScript is running");

fetch("words.json")
    .then(response => response.json())
    .then(words => {

        const today = new Date();

        const dayNumber = today.getDate();

        const wordIndex = dayNumber % words.length;

        const currentWord = words[wordIndex];

        wordElement.textContent = currentWord.word;
        pronounceElement.textContent = currentWord.pronounce;
        meaningElement.textContent = currentWord.meaning;
        exampleElement.textContent = currentWord.example;
        translationElement.textContent = currentWord.translation;
        
        console.log(wordIndex);

    });

