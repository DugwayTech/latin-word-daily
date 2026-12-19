
const wordElement = document.getElementById("word");
const pronounceElement = document.getElementById("pronounce");
const meaningElement = document.getElementById("meaning");
const exampleElement = document.getElementById("example");
const translationElement = document.getElementById("translation");
const dateElement = document.getElementById("current-date");


fetch("words.json")
    .then(response => response.json())
    .then(words => {

        const today = new Date();
        dateElement.textContent = today.toLocaleDateString("en-US", {
            weekday: "long",
            year: "numeric",
            month: "long",
            day: "numeric"
        });

        const startDate = new Date(2026, 11, 25);


        const todayUTC = Date.UTC(
            today.getFullYear(),
            today.getMonth(),
            today.getDate()
        );

        const startUTC = Date.UTC(2026, 11, 25);

        const daysPassed = Math.round(
            (todayUTC - startUTC) / 86400000
        );


        const dayNumber = today.getDate();

        const wordIndex = Math.max(0, daysPassed) % words.length;

        const currentWord = words[wordIndex];

        wordElement.textContent = currentWord.word;
        pronounceElement.textContent = currentWord.pronounce;
        meaningElement.textContent = currentWord.meaning;
        exampleElement.textContent = currentWord.example;
        translationElement.textContent = currentWord.translation;

        console.log(`Latin words completed: ${words.length} / 365`);


    });

