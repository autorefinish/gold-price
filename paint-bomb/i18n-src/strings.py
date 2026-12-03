# Source strings for Paint Bomb Rush. EN is the default and is embedded in index.html;
# every other language is a JSON file in assets/i18n/ with exactly these keys.
# {name} placeholders must be kept; text inside <b>..</b> may be translated, tags must stay.
EN = {
 # colours
 "color.0": "White", "color.1": "Red", "color.2": "Yellow", "color.4": "Blue",
 "color.3": "Orange", "color.6": "Green", "color.5": "Purple", "color.7": "Brown",
 # title screen
 "ui.title": "Paint Bomb Rush",
 "ui.tagline": "Paint the charging monsters in the <b>target color</b> to knock them out!",
 "ui.rule1": "<b>Drag</b> to move left and right. Firing is automatic",
 "ui.rule2": "Switch <b>paint color</b> with the buttons at the bottom",
 "ui.rule3": "A color not in the target <b>taints</b> a monster → reset it to white with <b>thinner</b>",
 "ui.rule4": "Paint splashes, so <b>nearby monsters get painted too</b>",
 "ui.rule5": "Drive through <b>gates</b> on the road to power up",
 "ui.mute": "Sound on/off", "ui.difficulty": "Difficulty", "ui.language": "Language",
 "ui.shop": "🛒 Shop", "ui.start": "Start", "ui.close": "Close", "ui.owned": "Owned",
 "ui.startStage": "Start stage", "ui.startFrom": "Start from stage {n}",
 "ui.thinner": "Thinner", "ui.titleScreen": "Title screen",
 "ui.nextTarget": "Next target: {dot} <b>{color}</b> ({mix})",
 # meta / records
 "meta.best": "{diff} best", "meta.bestStage": "Best", "meta.weapons": "Weapons", "meta.coinX": "Coins ×{x}",
 # difficulty
 "d.easy": "Easy", "d.normal": "Normal", "d.hard": "Hard",
 "dd.easy": "Slower, fewer monsters · Hearts +2", "dd.normal": "Standard difficulty", "dd.hard": "Faster and more of them · Hearts -1 · Coins ×1.5",
 # weapons
 "w.pistol": "Paint Gun", "w.shotgun": "Shotgun", "w.gatling": "Gatling", "w.bazooka": "Bazooka", "w.laser": "Laser",
 "w.homing": "Homing Missile", "w.bounce": "Bounce Ball", "w.roller": "Paint Roller", "w.spray": "Spray",
 "w.chain": "Lightning Brush", "w.mortar": "Mortar", "w.boomerang": "Boomerang", "w.twin": "Twin Mixer",
 "wd.pistol": "Balanced starter", "wd.shotgun": "3-way spread", "wd.gatling": "Very fast fire", "wd.bazooka": "Big blast radius",
 "wd.laser": "Pierces a whole line", "wd.homing": "2 seeking shots", "wd.bounce": "Bounces up to 3 times", "wd.roller": "Wide rolling wave",
 "wd.spray": "Short-range fan spray", "wd.chain": "Chains to 4 monsters", "wd.mortar": "Lobbed, huge blast", "wd.boomerang": "Hits going out and coming back", "wd.twin": "Fires both target colors at once",
 # monsters
 "e.grunt": "Slime", "e.runner": "Runner", "e.tank": "Golem", "e.knight": "Shield Knight", "e.bat": "Paint Bat", "e.splitter": "Splitter",
 "e.mini": "Mini", "e.chameleon": "Chameleon", "e.sponge": "Sponge", "e.ghost": "Ghost", "e.bomber": "Bomb Slime", "e.washer": "Wash Slime",
 "et.tank": "Must be painted twice", "et.knight": "Hit the shield 3 times to break it before painting",
 "et.bat": "Flies in a zigzag. Aim carefully", "et.splitter": "Splits into 2 white minis when defeated",
 "et.chameleon": "Changes color every few seconds. Be quick!", "et.sponge": "Each new color must hit twice to soak in",
 "et.ghost": "Paint passes through while it's see-through. Shoot when visible",
 "et.bomber": "Splashes the target color on nearby monsters when defeated (chain!)",
 "et.washer": "Washes nearby monsters back to white. Take it out first!",
 # obstacles
 "o.barricade": "Barricade", "o.barrel": "Paint Barrel", "o.puddle": "Sticky Puddle",
 "ot.barricade": "Blocks paint. Shoot it down or dodge it!", "ot.barrel": "Rolling in! Hit it 3 times or dodge it", "ot.puddle": "Slows your movement",
 # bosses
 "b.boss": "King Slime", "b.octo": "Paint Octopus", "b.mirror": "Mirror Knight", "b.dragon": "Rainbow Dragon",
 "bt.boss": "Keeps summoning minions", "bt.octo": "Shoot the ink balls. If they hit, your view gets blotted",
 "bt.mirror": "Paint bounces off the raised shield. Attack when it's down!", "bt.dragon": "Flies side to side and keeps changing color",
 # gates
 "g.ammo": "+1 Shot", "g.rate": "Fire rate +25%", "g.splash": "Splash +30%", "g.thinner": "Thinner +5", "g.hp": "Heart +1",
 "g.ammo_minus": "-1 Shot", "g.rate_minus": "Fire rate -20%", "g.thinner_minus": "Thinner -3",
 # daily modifiers
 "dm.speed": "Lightning Dash", "dm.giant": "Giant Day", "dm.gold": "Gold Rush", "dm.roulette": "Weapon Roulette", "dm.swarm": "Swarm Attack", "dm.bossrush": "Boss Rush",
 "dmd.speed": "Monsters are 35% faster · Score ×1.3", "dmd.giant": "Monsters are big and slow but need painting twice · Score ×1.2",
 "dmd.gold": "Only 3 hearts · Coins ×2", "dmd.roulette": "Your weapon changes randomly every 8 seconds",
 "dmd.swarm": "60% more monsters · Score ×1.2", "dmd.bossrush": "Bosses come early and are 1.5× tougher",
 # in-game effects
 "fx.smashed": "Smashed!", "fx.pop": "Pop!", "fx.sticky": "Sticky!", "fx.bossAppears": "{name} appears!",
 "fx.shieldBroken": "Shield broken!", "fx.soaking": "Soaking in…", "fx.again": "Once more!", "fx.tainted": "Tainted!",
 "fx.boom": "Boom!", "fx.split": "Split!", "fx.combo": "{n} combo!", "fx.bossHit": "Hit! +100", "fx.washed": "🫧 {n} washed!",
 "fx.ink": "Ink!", "fx.shieldUp": "Shield!", "fx.reflecting": "Paint bounces off now",
 # HUD
 "hud.stage": "STAGE {n} · {icon} {diff} · Target", "hud.daily": "📅 Daily {n}/2 · {icon} {mod}",
 "hud.info": "{weapon} · Shots ×{lanes} · Rate x{rate} · Splash x{splash}", "hud.newEnemy": "NEW MONSTER!",
 "hud.target": "Target: {color}", "hud.mix": "Mix {mix} to paint them!",
 # daily challenge
 "daily.card": "📅 Today's challenge", "daily.weapon": "Weapon: {weapon}", "daily.targets": "Target {a} → {b}",
 "daily.todayBest": "Today's best {n}", "daily.streak": "🔥 {n}-day streak", "daily.everyday": "Daily coin reward!",
 "daily.claimed": "Reward claimed", "daily.go": "Play", "daily.rank": "🏆 Ranking",
 "daily.done": "🏆 Daily challenge complete!", "daily.over": "Daily challenge over", "daily.scoreMul": "Score {score} × {mul}",
 "daily.newBest": "Today's best!", "daily.tries": "Tries: {n}", "daily.reward": "Today's reward", "daily.finishBonus": "(includes finish bonus)",
 "daily.rewardDone": "Today's reward is already claimed. Go for a new record!", "daily.retry": "Try again",
 "daily.stage1": "Stage 1 clear! 🎉", "daily.stage2": "Stage 2 ▶",
 # ranking
 "board.login": "The ranking is shared with people this game is shared with (sign-in required)", "board.loading": "Loading ranking…",
 "board.empty": "No records yet today. Be the first!", "board.title": "🏆 Today's ranking", "board.me": "Me", "board.player": "Player",
 "board.error": "Couldn't load the ranking",
 # stage clear / game over
 "clear.title": "STAGE {n} CLEAR! 🎉", "clear.hpBonus": "Heart bonus +{n}", "clear.reward": "Clear reward", "clear.openShop": "🛒 Open shop",
 "over.title": "GAME OVER", "over.reached": "{icon} {diff} · Reached STAGE {n}", "over.newBest": "New {diff} best!", "over.best": "{diff} best {n}",
 "over.thisRun": "This run", "over.keep": "Coins and upgrades are kept. Get stronger and try again!", "over.retry": "Play again",
 # shop
 "shop.title": "🛒 Upgrade Shop", "shop.weapons": "Weapons", "shop.abilities": "Abilities",
 "shop.note": "The next stage starts with {weapon}", "shop.next": "Next stage ▶", "shop.startGame": "Start game ▶",
 "shop.buy": "Buy", "shop.equip": "Equip", "shop.equipped": "Equipped", "shop.notOwned": "Not owned", "shop.lvBonus": "Rate/splash +{n}%",
 "shop.full": "Already full", "shop.done": "Done", "shop.maxLevel": "Max level",
 "pk.hp": "Max hearts +1", "pk.thinner": "Starting thinner +3", "pk.ammo": "Starting shots +1", "pk.coin": "Coin bonus +15%", "pk.heal": "Full heal",
 "pkd.hp": "Hearts {a} → {b}", "pkd.thinner": "Thinner at stage start {a} → {b}", "pkd.ammo": "Start each stage with {a} → {b} lanes",
 "pkd.coin": "Coin gain +{a}% → +{b}%", "pkd.heal": "Start the next stage with full hearts",
}
