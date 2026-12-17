
const wordElement = document.getElementById("word");
const pronounceElement = document.getElementById("pronounce");
const meaningElement = document.getElementById("meaning");
const exampleElement = document.getElementById("example");
const translationElement = document.getElementById("translation");


fetch("words.json")
    .then(response => response.json())
    .then(words => {

        const today = new Date();
        //You can use this to test by changing the day. 
        // Remember to remove!
        //const today = new Date(2026, 11, 26);

        const startDate = new Date(2026, 11, 25);

        //Log remove after program is complete
        //console.log(startDate);

        const todayUTC = Date.UTC(
            today.getFullYear(),
            today.getMonth(),
            today.getDate()
        );

        const startUTC = Date.UTC(2026, 11, 25);

        const daysPassed = Math.round(
            (todayUTC - startUTC) / 86400000
        );

        //Log remove after program is complete
        //console.log(daysPassed);

        const dayNumber = today.getDate();

        const wordIndex = Math.max(0, daysPassed) % words.length;

        const currentWord = words[wordIndex];

        wordElement.textContent = currentWord.word;
        pronounceElement.textContent = currentWord.pronounce;
        meaningElement.textContent = currentWord.meaning;
        exampleElement.textContent = currentWord.example;
        translationElement.textContent = currentWord.translation;

        //Log remove after program is complete
        //console.log(wordIndex);

    });

