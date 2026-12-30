const checkoutTest = {
    testName: "Checkout Test",
    browserName: "firefox",
    timeout: 5000,
    isPassed: false
};

console.log(checkoutTest.testName);
console.log(checkoutTest.browserName);
console.log(checkoutTest.timeout);
console.log(checkoutTest.isPassed); 

console.log(`Running ${checkoutTest.testName} on ${checkoutTest.browserName} with timeout of ${checkoutTest.timeout}ms.`);


function getResultMessage(isPassed: boolean): string {
    if (isPassed) {
        return "Test passed"
    } else {
        return "Test failed"    
    }
}

const returnValue = getRestultMessage(checkoutTest.isPassed);
console.log(returnValue)
