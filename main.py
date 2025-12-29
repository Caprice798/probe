let totalPoints = 0
let points = 0
let reaction = 0
let endTime = 0
let startTime = 0
let target = ""
let randomNumber = 0
let reaktionTimes: number[] = []
for (let index = 0; index < 10; index++) {
    basic.pause(1000)
    randomNumber = randint(0, 1)
    if (randomNumber == 0) {
        target = "A"
    } else {
        target = "B"
    }
    basic.showString(target)
    startTime = 0
    while (true) {
        if (input.buttonIsPressed(Button.A) && target == "A") {
            break;
        }
        if (input.buttonIsPressed(Button.B) && target == "B") {
            break;
        }
    }
    endTime = input.runningTime()
    reaction = endTime - startTime
    reaktionTimes.push(reaction)
    if (reaktionTimes < 300) {
        points = 10
    } else if (reaktionTimes < 600) {
        points = 7
    } else if (reaktionTimes < 900) {
        points = 50
    } else {
        points = 2
    }
    totalPoints += points
    basic.showLeds(`
        . # . # .
        . # . # .
        . . . . .
        # . . . #
        . # # # .
        `)
    basic.pause(500)
}
let sumReaction = 0
