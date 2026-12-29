const testNameA: string = "Login test";
const timeout: number= 5000;
const isPassed: boolean= true;

console.log(testNameA)
console.log(timeout)

console.log(typeof isPassed)


const browserName:string = "chromium";
const testCount: number= 5;
const isLogin: boolean= false

const message: string = `Running ${testCount} tests on ${browserName}.`

console.log(message)

const message2=`Running ${browserName} with ${testCount} tests.`
console.log(message2)

const baseUrl: string = "https://example.com";
const pagePath: string = "/login";
const loginUrl: string = `${baseUrl}${pagePath}`;
console.log(loginUrl)
