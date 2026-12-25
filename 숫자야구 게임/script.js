const gameState = {
    tries: 9

};


const submit_button = document.querySelector(".submit-button");
const number1 = document.getElementById("number1");
const number2 = document.getElementById("number2");
const number3 = document.getElementById("number3");
const results = document.getElementById("results");
const resultImg = document.getElementById("game-result-img");
const attempts = document.getElementById("attempts");


const answer = [];
while (answer.length < 3) {
    const num = Math.floor(Math.random() * 10);

    if (!answer.includes(num)) {
        answer.push(num);
    }
}

function clearinputs() {
    number1.value = "";
    number2.value = "";
    number3.value = "";
}



function check_numbers() {

    if (number1.value === "" || number2.value === "" || number3.value === "") {
        clearinputs();
        return;
    }

    gameState.tries--;
    attempts.textContent = gameState.tries;
    const include = [true, true, true];
    
    const guess = [
        Number(number1.value),
        Number(number2.value),
        Number(number3.value)
    ];


    let strike = 0;
    let ball = 0;
    for (let i = 0; i <= 2; i++) {
        if (answer[i] === guess[i]) {
            strike++;
            include[i] = false;
        }
    }
    for (let i = 0; i <= 2; i++) {
        for (let j = 0; j <= 2; j++) {
            if (answer[i] === guess[j] && include[i] && include[j]) {
                ball++;
                break;
            }
        }
    }

    if (strike === 3) {
        resultImg.src = "./success.png";
        submit_button.disabled = true;
    } else if (gameState.tries === 0) {
        resultImg.src = "./fail.png";
        submit_button.disabled = true;
    }

    //가장 큰 div
    const row = document.createElement("div");
    row.classList.add("check-result");
    //왼쪽 점수
    const row_left = document.createElement("div");
    row_left.textContent = guess[0] + " " + guess[1] + " " + guess[2];
    row_left.classList.add("left");
    row.appendChild(row_left);

    //가운데 콜론
    const row_middle = document.createElement("div");
    row_middle.textContent = ":";
    row.appendChild(row_middle);

    //오른쪽 결과
    const row_right = document.createElement("div");
    if (ball === 0 && strike === 0) {
        const outEl = document.createElement("span");
        outEl.textContent = "O";
        outEl.classList.add("out", "num-result");
        row_right.append(outEl);
    }
    else {
        row_right.textContent = strike + " ";
        //각 디자인 적용할 strike를 위한 span
        const strikeEl = document.createElement("span");
        const ballEl = document.createElement("span");
        strikeEl.textContent = "S";
        ballEl.textContent = "B";
        strikeEl.classList.add("strike", "num-result");
        ballEl.classList.add("ball", "num-result");

        row_right.append(strikeEl);
        row_right.append(" ");
        row_right.append(ball);
        row_right.append(ballEl);
    }

    row.appendChild(row_right);
    row_right.classList.add("right");
    results.appendChild(row);

    clearinputs();
}

attempts.textContent = gameState.tries;
clearinputs();
results.textContent = "";
results.style.width = "100%";



