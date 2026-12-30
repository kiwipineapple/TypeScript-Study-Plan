
function getRestultMessage(isPassed: boolean): string {
    if (isPassed) {
        return "Test passed"
    } else {
        return "Test failed"    
    }
}

const passedMessage = getRestultMessage(true);
const failedMessage = getRestultMessage(false);

console.log(passedMessage);
console.log(failedMessage);