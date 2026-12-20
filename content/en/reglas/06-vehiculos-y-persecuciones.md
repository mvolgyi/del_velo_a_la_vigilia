---
nombre: "Vehicles and Chases"
fuente: 30cfc473b83eedd7
---

# Vehicles and Chases

Málaga at night belongs to whoever has a car.

## Driving

Getting from Huelin to the city center doesn't call for a roll. Under stress (fleeing, tailing someone, swerving to avoid a crash), roll @tirada{attributes.dexterity+skills.drive|2|Dexterity + Drive (Diff. 2)}.

**Following a car** without being noticed is @tirada{attributes.wits+skills.drive|2|Wits + Drive (Diff. 2)}, one roll per leg (every ten minutes or every change of neighborhood). Whoever drives rolls it or, if Elías is at the wheel, whoever is guiding him. A short trip, like Carretería to Martiricos, is a single leg; on a long one, two successes in a row get you to the destination. On a success, they don't see you. On a failure, they see you and whoever is driving the other car changes plans: in Act 2, Salas doesn't go up that night.

Add the vehicle's **handling** to the pool. A **total failure** (no successes) on the stressed Dexterity + Drive roll is a collision: the car loses 1 structure. It doesn't count in contests or when following a car.

Street conditions raise the difficulty of a single roll and, in a contest (chases, ramming), which has no difficulty, each +1 takes away 1 die. Difficulty never goes above 4. Both drivers on the same street suffer the condition; only "lights off" is suffered by whoever turns them off. Whoever picks the route (usually the one fleeing) is the one who pays the Danger.

| Condition | Difficulty | Dice in a contest | Danger |
|---|---|---|---|
| Clear street, tense driving (base) | 2 | no change | no |
| Rain or wet asphalt by the port | +1 | −1 | no |
| At night with the lights off (to stay unseen) | +2 | −2 | no |
| Pedestrian alley in the historic center | +2 | −2 | no |
| Wrong way down the Alameda | +2 | −2 | +1 |

In an alley, the van and the ambulance lose a further 2 dice (−4 in all).

## The Chronicle's Vehicles

| Vehicle | Seats | Structure | Handling | Speed | Armor | Location |
|---|---|---|---|---|---|---|
| @vehiculo{utilitario-elias} | 5 | 6 | 0 | slow | 0 | Somnia alley (Act 1); with Elías until they get the Seat out |
| @vehiculo{seat-celula} | 5 | 7 | 0 | normal | 0 | Huelin garage |
| @vehiculo{sedan-somnia-1} | 5 | 8 | 0 | fast | 1 | Plaza de Huelin, across from Elías's building entrance |
| @vehiculo{sedan-somnia-2} | 5 | 8 | 0 | fast | 1 | Carretería, across from Somnia |
| @vehiculo{ambulancia-somnia} | 4 | 10 | −1 | slow | 0 | Somnia loading dock |
| @vehiculo{furgoneta-ghoul} | 3 | 9 | −1 | slow | 0 | Muelle Uno, cargo docks |
| @vehiculo{taxi-malaga} | 5 | 6 | 0 | normal | 0 | Taxi rank at María Zambrano station |
| @vehiculo{patrulla-policia} | 5 | 8 | +1 | fast | 0 | Provincial Police Headquarters |

The beater is old and dependable: Elías drives it, and it doesn't go into the tower or into Somnia. Dr. Salas's black car is the Carretería sedan. Taking the Seat out, by day or by night, puts its plate on Gálvez's list the following night.

## Chases

A single **advantage counter**, from 0 to 4, in favor of whoever is fleeing. It has the same scale as the one in Act 1, which is run on foot and counts steps; by car it is resolved with the rolls below. It starts at 2, or at 3 if the one fleeing got out first.

Each round (one street, one bend), the one fleeing and the pursuer roll Dexterity + Drive + handling, opposed. The winner moves the counter 1 in their favor (2 on a margin of 3 or more). A tie doesn't move it. With several pursuers, each rolls separately and the best margin moves the counter. A passenger can spend their action navigating, @tirada{attributes.wits+skills.streetwise|2|Wits + Streetwise (Diff. 2)}: on a success, the driver adds 1 die that round.

- **4: they escape.** They lose their pursuers in traffic or in a parking garage.
- **0: they're caught.** The pursuer can cut them off, ram them, or fire at point-blank range.
- **Six rounds unresolved:** a patrol car arrives and the chase ends. Both cars have to break off: whoever is fleeing gets away if they ditch or hide the car that same round; the pursuer withdraws. If the car belongs to the cell, +1 Danger (the license plate goes into the report).

**Speed** tips the scales on a straight stretch (an avenue, the port highway): fast against normal, or normal against slow, adds +1 die; fast against slow, +2. In alleys, it doesn't count. For example, the Seat (normal) flees from a sedan (fast) down an avenue. The sedan rolls with +1; if it wins by a margin of 2, the counter drops from 2 to 1.

**Desperation by Creed.** Desperation dice go into the round's roll when the driver, or most of the cell, fits the Creed:
- **Martial:** they give chase to catch up and fight, or they ram.
- **Underground:** they flee, hide, or tail a car without being seen.
- **Entrepreneurial:** the car is what has to be obtained or protected.
- **Faithful:** there's an innocent in the car or in the street.
- **Inquisitive:** they're following a lead.

Each 1 on the Desperation dice is +1 Danger, as always. An Overreach behind the wheel leaves a witness with a name: the Perchel terrace with its tables, the patrol car that writes down the plate, the camera on the Alameda.

## Ramming and Running Down

Ramming is a contest: Dexterity + Drive against the other driver's Dexterity + Drive, or against Dexterity + Athletics if the target is a pedestrian. Damage = **margin + 2** (margin + 3 if the van or the ambulance rams). Outside a chase it is the same contest; losing it moves no counter.

- **The rammer wins:** the damage goes to the other car's structure and its occupants take 1 Superficial each (2 on a margin of 3 or more). The rammer loses half that damage in structure (rounded down) and its occupants take 1 Superficial.
- **The rammer loses:** there's no damage and the rival moves the counter 1 in their favor.
- **A pedestrian:** getting hit is Superficial at low speed (street, parking lot) and Aggravated at high speed (chase, avenue): broken bones.

## Shooting From or At a Vehicle

- **Passengers shooting:** −2 dice while the car is moving, −3 if the opposing driver won this round's roll.
- **A driver who shoots:** −3 dice to the shot and −3 dice to their driving roll that round.
- **At the occupants:** the car is cover (−2 dice to the attacker), and anyone inside defends with their full pool. Between movement and cover, the larger one applies; the penalty for a driver who shoots is added separately.
- **Tires:** aiming at a wheel is @tirada{attributes.composure+skills.firearms|3|Composure + Firearms (Diff. 3)}. The same penalties apply. On a success, the driver has −2 dice to Drive until they stop. On a failure, the shot hits the bodywork and the driver hears it.
- **The driver:** if the driver is incapacitated, the car crashes on the following round unless someone grabs the wheel with @tirada{attributes.dexterity+skills.drive|3|Dexterity + Drive (Diff. 3)}. A crash like that does 4 damage to the structure and 2 Superficial damage to each occupant (1 with a seatbelt), and the chase is over for that car.

## Vehicle Damage

Each vehicle has **structure** (from 6 to 10). At half or less (rounded up: 4 on the Seat) it's **crippled**: −1 die to Drive, and it drops one step of speed (fast, normal, slow; slow doesn't drop further). At 0, it's **destroyed**: it won't run.

- **Firearm:** half its damage to the structure, rounded down, minimum 1 before armor.
- **Molotov:** 2 to the structure and the car catches fire: 1 more per round. Putting it out is an action with a fire extinguisher; without one it can't be put out. The occupants take 1 Aggravated damage per round (fixed; armor doesn't reduce it) until they get out; getting out is an action and costs 1 Aggravated.
- **Ramming:** the damage given above.
- **Armor:** subtracts its value from each hit's damage, both to the structure and to the occupants, and can reduce it to 0.

## Stealing a Car

Breaking into and hot-wiring an old car is @tirada{attributes.dexterity+skills.larceny|2|Dexterity + Larceny (Diff. 2)}. A modern one with a proximity key also calls for @tirada{attributes.intelligence+skills.technology|3|Intelligence + Technology (Diff. 3)}, or taking the key from its owner. On a failure the alarm goes off: the whole street looks, and it adds +1 Danger.

Somnia's sedans carry a **fleet GPS** and have thugs inside: they have to be dealt with first, and that is a scene, not a roll. With the stolen car, whoever hunts for the tracker rolls @tirada{attributes.wits+skills.technology|2|Wits + Technology (Diff. 2)}. On a success they disable it. On a failure, a black car shows up behind them within twenty minutes. Before disabling it, you can read its route history: it gives routes and addresses, and the Storyteller decides what's there.

Every car stolen in an area with cameras (the Alameda, Calle Larios, María Zambrano station) adds +1 Danger. Stealing the patrol car adds +2: the plate goes on the precinct's list that same night.

## Getting In, Getting Out, and Riding

In Foundry, each vehicle is a token. To get in, place your token next to it and use the **Get In** button on the vehicle token's HUD; to get out, **Get Out**. Passengers ride inside: they disappear from the map and move with the vehicle. No more people fit than there are **seats**; the first to get in is the driver, unless the Storyteller reassigns the role.
