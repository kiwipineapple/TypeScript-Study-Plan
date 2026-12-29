const isLoggedIn: boolean = true
if (isLoggedIn) {
    console.log("Login successful")
} else {
    console.log("Login failed")
}



const retryCount2: number = 4;
const maxRetries: number = 3;

if (retryCount2 < maxRetries) {
    console.log(`Retry allowed.`)
} else {
    console.log(`Retry limit reached.`)
}
