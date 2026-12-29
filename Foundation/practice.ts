const testNameB: string = "Login test";
const browserNameB: string = "chromium";
const isPassedB: boolean = true;
let retryCountB: number = 2;

const messageB: string = `Running ${testNameB} on ${browserNameB}.`;
console.log(messageB);

if (isPassedB) {
    console.log("Test passed.");
} else {
    console.log("Test failed.");
    retryCountB += 1;
}

console.log(`Retry count: ${retryCountB}`);
