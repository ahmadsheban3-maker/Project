const mineflayer = require('mineflayer')
const fs = require('fs')

const host = process.argv[2]
const port = parseInt(process.argv[3])
const channel = process.argv[4]

function createBot(){

const bot = mineflayer.createBot({
  host: host,
  port: port,
  username: "DiscordMCBot"
})

bot.on('login', () => {
  console.log("Joined Java server")
})

bot.on('chat', (username, message) => {

  const msg = `[MC] ${username}: ${message}\n`
  fs.appendFileSync("discord_chat.txt", msg)

})

bot.on('spawn', () => {

setInterval(()=>{
bot.setControlState('jump', true)
setTimeout(()=>bot.setControlState('jump', false),500)
},30000)

})

setInterval(()=>{

if(fs.existsSync("mc_chat.txt")){

const msg = fs.readFileSync("mc_chat.txt").toString()

bot.chat(msg)

fs.unlinkSync("mc_chat.txt")

}

},2000)

bot.on('end', () => {

console.log("Reconnecting...")

setTimeout(createBot,5000)

})

bot.on('error', console.log)

}

createBot()