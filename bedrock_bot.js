const bedrock = require("bedrock-protocol")

const host = process.argv[2]
const port = parseInt(process.argv[3])

function start(){

const client = bedrock.createClient({
  host: host,
  port: port,
  username: "DiscordBedrockBot",
  offline: true
})

client.on("join", ()=>{
console.log("Joined Bedrock server")
})

client.on("disconnect", ()=>{

console.log("Reconnecting...")

setTimeout(start,5000)

})

client.on("error", console.log)

}

start()