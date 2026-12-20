---
nombre: "Martiricos — The Tower and the Satellite Lab"
intro: "The scene for “Follow Salas” (Act 2). Two floors of the same tower by the Guadalmedina: downstairs, the lobby with the turnstiles and Rafa, the watchman; upstairs, on the 6th floor, the lab that a shell company rents for Somnia, where Dr. Salas refines Compound A and schedules the surgeries. Rules for the whole tower. NOISE is whatever reaches Rafa's desk (a turnstile beeping, the elevator, the river-door alarm): Rafa will look within two minutes and leaves the desk empty; if he finds someone or something forced, he confirms it. Without Salas, that is a private patrol in twenty minutes (+1 Danger, and the night is over); with Salas upstairs, he tells her by radio, and it is DETECTED. DETECTED is whatever reaches Salas (what she sees or hears upstairs, what her screens show, a Noise Rafa confirms to her): +1 Danger, Marcos goes to Elías's apartment that night, and Salas calls the thug (F4) and tries to leave. CAMERAS: the 6th-floor ones belong to Somnia; frozen from F4 or F9, they loop until dawn; unfrozen, the hallway rule applies (F7), and if at the end of the night someone was recorded and nobody erased it, +1 Danger, once. The lobby ones belong to the management and keep a month: if there are detected, Somnia asks for that footage and the pressure rises a rung on every hunter who appears in it. Salas's schedule is in the airlock (F5)."
fuente: 90f1f7c55a82ea16
---

# F1. Lobby {sala: Vestíbulo}
tokens: rafa-vigilante

:::leer
Pale marble, a plastic ficus, and a screen showing the logo of an accounting firm. Behind the desk, a watchman of about sixty works a crossword with the radio turned low. Between him and the elevators there are three glass turnstiles with card readers, lit green. To the right, the stairwell door. The radio crackles, and the watchman turns it down without looking up.
:::

**What's here.** A camera over the door and another over the turnstiles: they belong to the tower's management and @npc{rafa-vigilante|Rafa} watches them, not Somnia; they keep a month. Tuesdays and Fridays the visitor list reads “Laboratorios Aldaia, floor 6”: that is Somnia under another name. Behind the desk hangs a board of vendor cards; one of them opens the airlock (F5). The hunters' Somnia cards were cancelled after the blackout and don't open the turnstiles; Rafa doesn't know them. He wants no trouble: “Kids, I haven't seen this. I'm busy with my crossword.”

**What happens.** The fast route, but their faces end up on tape. Turnstiles without a card: @tirada{attributes.dexterity+skills.larceny|2|Dexterity + Larceny (Diff. 2)}; on a failure, the turnstile beeps and Rafa gets up. An excuse: @tirada{attributes.manipulation+skills.subterfuge|2|Manipulation + Subterfuge (Diff. 2)}; on a success he logs them as an Aldaia visit; on a failure he makes them sign the book (a real name stays on paper; with a false one, the handwriting does). Winning him over: @tirada{attributes.charisma+skills.persuasion|2|Charisma + Persuasion (Diff. 2)}, with 2 extra dice for the Guard, colleague to colleague; on a success he looks away and warns them by radio when “the doctor” comes down; on a failure he keeps an eye on them, and any Noise that night is confirmed. A hundred-euro note on the crossword counts as a success, but Rafa remembers the face of whoever gave it. Lifting a card off the board with Rafa watching: @tirada{attributes.dexterity+skills.larceny|2|Dexterity + Larceny (Diff. 2)}; on a failure, he sees it in their hand.

**For the Storyteller.** The Noise, detected, and camera rules are on the scene's first page (“Salas”). The Guard knows a watchman's routine without rolling: Rafa's dispatch radios him on the hour, every hour, and each time Rafa goes to check a Noise, the desk is left alone for two minutes. *What if they subdue Rafa?* Tying him up or locking him in the meter room is easy: he is sixty and no fighter. But on the hour dispatch calls and nobody answers: a patrol in twenty minutes (+1 Danger). And if Salas, coming down at one, doesn't see him in his chair, detected. Rafa's shift ends at four; the lobby stays empty until seven. Exits: the street, the elevators (F2), the stairwell (F3).

# F2. Elevators {sala: Ascensores}

:::leer
Two brushed-steel doors and a panel with the floor numbers. One of the elevators has the 6 button covered with a strip of gray tape and, on top of it, in marker: “key only.” The other hums, parked on the 3rd floor. While you watch, the car with the gray tape drops a floor by itself and stops with a click.
:::

**What's here.** The taped elevator goes up to the 6th floor only with Salas's key or card. The other one reaches the 5th; from there, one flight of stairs leads to the landing of the 6th (F4). The panel keeps a log of every trip, with its time.

**What happens.** Forcing the keyed elevator's panel: @tirada{attributes.intelligence+skills.technology|2|Intelligence + Technology (Diff. 2)}. On a success, the car goes up and the trip is logged, and nobody checks the log that night. On a failure, it rings at Rafa's desk: Noise. Reading the log, with the same roll: Salas's card goes up Tuesdays and Fridays at 23:05 and comes down at one; and once every few weeks it goes up at 04:10, when Rafa has already left. That hour is the surgeries (F12).

**For the Storyteller.** With Salas upstairs, the keyed elevator is parked on the 6th: calling it rings up there. If she is seated in her office, she hears it: detected; during her round (F5), she doesn't. The elevator leaves the cell on the landing, in front of the F4 camera. The no-risk route is the other elevator to the 5th and a flight on foot. Exits: the lobby (F1), the 6th-floor landing (F4).

# F3. Emergency Stairwell {sala: Escalera de emergencia (planta baja)}

:::leer
Gray-painted concrete, a cold handrail, and a door with a panic bar that opens onto the riverside promenade. Outside you hear a jogger's sneakers and the water barely moving between the walls of the riverbed. The light comes on with a sensor, a second late, and far above, another light comes on by itself and goes out again.
:::

**What's here.** The river door has no camera. From outside it opens only with the service key, which hangs in a coded box beside the door for the cleaning crew's seven o'clock shift. It has a contact alarm that sounds at Rafa's desk. Six flights of stairs up to the 6th floor. A metal door connects to the lobby (F1) and to the meter room.

**What happens.** This is the river route: slow, with no management cameras. Two steps. The lock: with the key from the box, no roll (the Cleaner knows the usual code cleaning companies use; the others, @tirada{attributes.wits+skills.larceny|3|Wits + Larceny (Diff. 3)} to work it out), or pick it with @tirada{attributes.dexterity+skills.larceny|2|Dexterity + Larceny (Diff. 2)}. The contact: stick a magnet on the sensor before opening, with @tirada{attributes.intelligence+skills.technology|2|Intelligence + Technology (Diff. 2)}. On a success, they are in without a sound. On a failure, or if they open without touching the contact, the alarm goes off: without Salas, it is Noise and Rafa goes to look; with Salas upstairs, it counts as detected, because Rafa calls her about an alarm he can't explain.

**For the Storyteller.** The six flights call for no roll. The F4 camera watches the mouth of the stairwell. Leaving this way is the escape if the lobby goes wrong: the panic bar opens from inside, but it also trips the contact, and by then it rarely matters. Exits: the riverside promenade, the lobby (F1), the 6th-floor landing (F4).

# F4. 6th-Floor Landing {sala: Rellano de la planta 6}

:::leer
The landing smells of disinfectant, with something sweet underneath. The only light is the green exit sign. Facing the elevator, a white door with no name, its card reader blinking red. Over the frame, a small camera with its indicator light on. From somewhere behind the door comes a low, constant hum.
:::

**What's here.** The arrival point from the elevator and the stairwell. The camera over the frame belongs to Somnia and is wired to the servers (F9). The airlock door (F5) requires a card. Beside the reader, a junction box with the wiring for this area's cameras.

**What happens.** Freezing the F4 and F5 cameras from here: @tirada{attributes.intelligence+skills.technology|3|Intelligence + Technology (Diff. 3)}; from F9 it is Diff. 2 and all of them freeze. On a success, they loop until dawn. On a failure, the camera logs the tampering: with Salas upstairs, detected; without her, the recording keeps their faces. It can be retried from F9. Crossing the landing without freezing the camera follows the F7 rule.

**For the Storyteller.** **The thug.** He carries a pistol and a baton, and a radio to Salas. His order is to get her out of the tower, not to kill anyone: once she is safe, they both leave, and he doesn't chase anyone beyond the building. If they are detected, he goes up in the keyed elevator and reaches the landing in two minutes; he waits there with the car open until Salas comes down. The landing is the choke point of the floor: elevator, stairwell, and airlock all open onto it. If someone blocks him, he shoves them aside with the baton; he draws the pistol only if they point something at him. He doesn't go down the stairs after anyone. To avoid him, the cell can wait in F6 or F9 for about three minutes, until they are gone, or cross to the stairs with @tirada{attributes.dexterity+skills.stealth|3|Dexterity + Stealth (Diff. 3)} per head; on a failure, he sees them and fights. The Guard talks to him professional to professional: with @tirada{attributes.manipulation+skills.intimidation|2|Manipulation + Intimidation (Diff. 2)}, the thug hesitates for a minute before doing anything, which is enough for the others to get past. Stat block: @npc{maton-somnia|Somnia thug}. Killing him: +2 Danger. Exits: the elevators (F2), the stairwell (F3), the airlock (F5).

# F5. Airlock {sala: Esclusa}

:::leer
A narrow room of white tile with lockers, hanging lab coats, and a knee-operated sink. On the wall, a laminated sign with the handwashing protocol; on the floor, a foot-pedal bin full of used gloves. Beyond the far door the hum grows louder, and somewhere far off a door closes.
:::

**What's here.** Lab coats, gloves, masks, and shoe covers. With them on, a camera takes them for cleaning staff, which is enough for the next day's recording but doesn't fool Salas if she sees them. In an unlocked locker, Salas's spare lab coat with her ID: it opens F6, F8, F10, and F12, but not F9 or F11. The far door leads to the hallway (F7).

**What happens.** Opening the door from the landing without a card: @tirada{attributes.intelligence+skills.technology|2|Intelligence + Technology (Diff. 2)} or @tirada{attributes.dexterity+skills.larceny|3|Dexterity + Larceny (Diff. 3)}. A vendor card from F1 opens it with no roll. A failure leaves a denied access in the log; a second one in a row reaches Salas's phone: detected.

**For the Storyteller.** **Salas's schedule** (Tuesdays and Fridays; without Salas, the floor is empty all night):

| Time | Where Salas is |
|---|---|
| Before 23:05 | Nobody on the floor. The thug is in the garage. |
| 23:05 | She goes up, switches on the coffee maker in F6, and shuts herself in F11. |
| Seated in F11 | She watches the screens: anyone who crosses an unfrozen camera is at risk (F7). |
| 23:30, 00:00, and 00:30 | Her round (below). She doesn't watch the screens. |
| 01:00 | She comes down through here and the landing, with her notebook computer and the schedule. Anyone still in F4 or F5 runs into her. |

**The round** lasts ten minutes. Minute 0: she leaves F11 and locks it. Minutes 1 to 5: in the laboratory (F8), counting the vials in the refrigerator. Minutes 5 to 8: in the cold room (F10). Minute 8: she leaves down the hallway toward F11, and at minute 9 she opens her door. Anyone in the hallway or in F6 hears the key and the footsteps without rolling. Exits: the landing (F4), the hallway (F7).

# F6. Technicians' Room {sala: Sala de técnicos}

:::leer
Three desks with their monitors off, mugs with dregs of coffee, and a calendar from a pharmaceutical distributor. On one of the workstations, the photo of a little girl with a swimming diploma. In the kitchenette, the coffee maker's red light is on. A drawer doesn't quite close, and some paper sticks out of it.
:::

**What's here.** The workstations of the technicians who work days and don't know who for. On the desk with the photo, a nameplate: “M. Cano”; on the diploma, “Lucía, level 3”; stuck to the monitor, a note: “pick up Lucía 17:30, DON'T FORGET.” In the drawer, an order list with quantities of anticoagulant that make no sense for a testing lab. The coffee maker is warm: Salas switched it on when she arrived. The door has no lock.

**What happens.** Understanding why so much anticoagulant: @tirada{attributes.intelligence+skills.medicine|2|Intelligence + Medicine (Diff. 2)}. On a success, they understand that someone is drawing plasma from people lying still for hours without it clotting in the lines: it is what they saw with the sleepers, and the PhD Student connects it on his own. On a failure, they take it for a billing error.

**For the Storyteller.** This is the safe room: Salas doesn't come in on her round and the thug doesn't search the floor, so whoever waits here with the door closed doesn't roll. Exits: the hallway (F7).

# F7. Lab Hallway {sala: Pasillo del laboratorio}

:::leer
A long linoleum hallway with doors on both sides. At the far end, a dome camera with its indicator light on. Behind a frosted-glass door shines the reddish glow of a refrigerator. The last door in the hallway is closed, and a strip of yellow light shows under it.
:::

**What's here.** The camera at the end records the whole hallway and is wired to the servers (F9). The doors open, in order from the landing, onto F6, F8 (the frosted glass), F9, F12, and F11. Locks: F6, none; F8 and F12, with the ID from F5 or @tirada{attributes.dexterity+skills.larceny|2|Dexterity + Larceny (Diff. 2)}; F9 and F11, each with its own roll. The cold room (F10) opens from inside F8, with the same ID or the same roll.

**What happens.** **The unfrozen-camera rule** (here, in F4, and in F5): crossing them hugging the wall, under the blind spot, takes @tirada{attributes.dexterity+skills.stealth|3|Dexterity + Stealth (Diff. 3)} per head. On a success, they are not in the image. On a failure, they are recorded (see F1); and if Salas is also seated in F11, she sees them on the screen: detected. The Cleaner, in the coat from F5 and with the walk of someone who cleans at night, crosses without rolling. A failure on any lock on the floor is a click that carries down the hallway: if Salas is seated, detected; if she is on her round, only if it is the lock of the room she is in.

**For the Storyteller.** The strip of light under the F11 door says Salas is seated; without her, the door is dark. When her round starts you hear the key, the light goes out, and the footsteps head for F8: tell this to whoever is in the hallway; to anyone in F8, F9, or F10, ask for @tirada{attributes.wits+skills.awareness|2|Wits + Awareness (Diff. 2)}: on a success they hear her with a minute to spare; on a failure, when she is already at the door. Exits: the airlock (F5) and the five doors of the hallway.

# F8. Laboratory {sala: Laboratorio}

:::leer
Workbenches with microscopes, pipettes, and test-tube racks. A fume hood hums. Against the wall, a glass-door refrigerator full of vials of a dark liquid, almost black, that gleams faintly when the light hits it. On the island bench, an open notebook with handwritten notes.
:::

**What's here.** Where Compound A is refined. The vials in the refrigerator are the week's production. The protocol notebook logs doses, times, and “losses.” At the back, the door to the cold room (F10).

**What happens.** Understanding the protocol: @tirada{attributes.intelligence+skills.science|2|Intelligence + Science (Diff. 2)}, the PhD Student's territory. On a success, he knows which notebooks in F11 matter (the series on doses and “losses,” not the accounting ones): taking them costs one minute instead of three, and adds 2 dice to the roll to understand the schedule. On a failure, he can't tell them apart: they have to take them all. **The vials:** Salas counts the refrigerator on every round. If a vial is missing before her next round, it counts as detected; if it is taken after the last one (00:30), or without Salas, she notices the next day: +1 Danger in all, however many there are. Whoever injects one here follows the rules of the kitchen in Elías's apartment (C4), fever included.

**For the Storyteller.** With Salas, she gets here at minute 1 of each round and stays until 5. Whoever hears the key in F11 has a minute: slip out to the hallway and into F6, or into F9 if it is already open. Hiding behind the hood takes @tirada{attributes.dexterity+skills.stealth|3|Dexterity + Stealth (Diff. 3)} per head; on a failure, detected. The cold room is no hiding place: she walks in there at minute 5. Caught here, Salas negotiates (F11). *What if they smash the vials?* It's a noise she hears from any room: detected. Exits: the hallway (F7), the cold room (F10).

# F9. Server Room {sala: Sala de servidores}

:::leer
Two racks running flat out, a roar of fans that drowns out everything else, and an air conditioner dripping into a plastic tray. A console with a locked screen and a green light that blinks every three seconds, as if breathing.
:::

**What's here.** The floor's cameras, the access control, and the backup of the trial data. The door is locked: @tirada{attributes.dexterity+skills.larceny|2|Dexterity + Larceny (Diff. 2)}; on a failure, the click from F7.

**What happens.** Freezing the floor's cameras: @tirada{attributes.intelligence+skills.technology|2|Intelligence + Technology (Diff. 2)}. On a success, they loop until dawn; without Salas, what they already recorded can also be erased with an equal roll. Copying the volunteers' data: @tirada{attributes.intelligence+skills.technology|3|Intelligence + Technology (Diff. 3)}; on a success, the cell has the names of the sleepers and a schedule for the trials wing in which one bed carries a “TC” mark and a date. On a failure on either roll, the console raises a warning: with Salas upstairs, detected; without her, what was recorded stays unerased.

**For the Storyteller.** The “TC” bed is Encarna Morales Vega's, sixty-one, admitted “for a sleep study.” The date is that of the night the Vigil clock reaches 4: tell it to the table; the nights that remain, they count themselves. What “TC” means, nothing here says: the schedule in F11 or the notebook from the old wing (B6) explains it, where it reads “transfer to continuity.” Exits: the hallway (F7).

# F10. Cold Room {sala: Cámara fría}

:::leer
The cold hits you in the face. Steel freezer doors, shelves of portable coolers, and blood bags labeled with numbers, not names. A wall thermometer reads minus twenty. Behind you, the door swings shut on its own, with a hiss.
:::

**What's here.** The raw material: blood from the trial volunteers, sorted by “batch.” You enter from the laboratory (F8). One of the coolers bears a label with the convent's cross: inside, older bags with the same cross and a handwritten tag, “For the Prioress.” The bag numbers are those of the trial wristbands.

**What happens.** Reading the tag takes no roll; bearing what it says does: @tirada{attributes.resolve+skills.occult|2|Resolve + Occult (Diff. 2)}. On a success, they know where Compound A comes from and link each bag's number to a bed in the trials wing. Whoever then stays a moment and reads the bag numbers aloud, one by one, like someone naming the dead, gains ⚑{fe|+1|Nombrar los lotes de la cámara fría} (once per hunter). On a failure, they lose 1 point of Willpower (superficial damage) and are left with the image of the beds in a row under the red light. Staying more than a few minutes without a coat: 1 superficial Health damage per scene.

**For the Storyteller.** With Salas, this is the second stop on her round: she enters at minute 5 and stays until 8, looking for a bag from a batch. Whoever is inside when she enters runs into her: she doesn't fight or shout, she sets the bag down, raises her hands, and starts talking (F11). Without her, nobody comes. Exits: the laboratory (F8).

# F11. Salas's Office {sala: Despacho de Salas}
tokens: dra-salas (oculto)

:::leer
Gray carpet, shelves of medical journals, and a whiteboard full of formulas and names of days. On the desk, a pile of black-covered notebooks, a closed notebook computer, and an articulated lamp. On the wall, a crooked diploma.
:::

**What's here.** The **Compound A notebooks**, the night's goal. With Salas in the tower, also the lamp on, the chair still warm, and the **surgery schedule**: beds, dates, and initials (C. F. G., A. R. M., I. S. R.) in an untitled column and, in the last row, the words “continuity.” Salas takes it with her when she leaves. Without Salas, lamp off, chair cold, no schedule. The door is always locked.

**What happens.** With Salas, the window is her round: **seven minutes**, from when she enters the laboratory (minute 1) until she is back in the hallway (minute 8).
- **Opening:** @tirada{attributes.dexterity+skills.larceny|2|Dexterity + Larceny (Diff. 2)}, one minute.
- **The notebooks:** @tirada{attributes.dexterity+skills.stealth|2|Dexterity + Stealth (Diff. 2)} ⚑{metodo|+1|Steal the Compound A notebooks}, one minute with the PhD Student's success in F8, three without. On a success, the pile stays tidy and Salas discovers it only the next day (+1 Danger, no Marcos). On a failure, they take them anyway, but the gap shows: detected.
- **The schedule:** photographing it takes one minute, no roll; taking the sheet does too, but a missing sheet counts as detected. Understanding it: @tirada{attributes.intelligence+skills.investigation|2|Intelligence + Investigation (Diff. 2)}, two minutes (or later, from the photo), with 2 extra dice if the PhD Student succeeded in F8. On a success, the untitled column reads “@npc{quimera-suelta|Chimera},” and the last row is a **transfer to continuity** on the date of the **Vigil clock** (*Act 2*). On a failure, they are initials; set beside the TC mark in F9 or the notebook in B6, they make sense.

Three rounds a night. *Without Salas*, no window and no schedule: same roll, same beacon; the Vigil clock date comes from F9 and B6. The laptop is encrypted (the IT Guy, a week); if Salas misses it, detected.

**For the Storyteller.** Announce minute 8 with footsteps. **If they catch her**, Salas doesn't fight: she wants out alive, with her laptop. “Kid, you've got no idea what you're touching. Let's talk.” She trades truths for her life: the sleepers are alive, and unplugging them at once kills them; Marcos is no employee; the money comes from “people with lawyers in Madrid.” She never names the convent. If they let her go or she reaches the phone, she calls the thug: detected. Cutting her off: @tirada{attributes.dexterity+skills.athletics|3|Dexterity + Athletics (Diff. 3)}; on a success, she doesn't reach the radio; on a failure, she slips free (she is a ghoul) and the radio crackles. Tied up, the thug finds her at one. Taking her means carrying her, resisting, down six flights: @tirada{attributes.strength+skills.athletics|2|Strength + Athletics (Diff. 2)}; on a failure, he catches them on the third floor. If they get out with her: +2 Danger, everyone's pressure rises a rung, and Marcos goes to the apartment to look for her; the second night she escapes, and Act 3 finds her back in place. Killing her: +2 Danger, and in Act 3 her table (E5) is empty. Exits: the hallway (F7).

# F12. Procedure Room {sala: Sala de procedimientos}

:::leer
White tile, a surgical table under a huge, unlit lamp, an anesthesia machine with a black screen. The instrument cart still holds a gauze pad with dried blood. It smells of bleach, and that isn't enough. In the waste bin, something white and plastic, cut clean.
:::

**What's here.** This is where the schedule's “surgeries” happen: the implants in the continuity volunteers. In the bin, a cut Somnia wristband with a trial number, like those in F10. The door opens with the ID from F5 or with @tirada{attributes.dexterity+skills.larceny|2|Dexterity + Larceny (Diff. 2)}.

**What happens.** Recognizing what was operated on here: @tirada{attributes.intelligence+skills.medicine|2|Intelligence + Medicine (Diff. 2)}. On a success, it is graft surgery, not sleep-trial work: bones and glands, sutures not made to close. On a failure, they see only an operating room that is too clean. The Cleaner smells that the bleach is this week's and that it was applied in a hurry. Whoever lies down on the table, under the unlit lamp, only to know what it feels like, gains ⚑{carne|+1|Acostarse en la camilla de F12} (once per hunter). The cut wristband goes on Elías's corkboard, with nine years of evidence.

**For the Storyteller.** On an ordinary night, the room is empty and dark. **The night of the transfer** is different: if the outing to the tower is the one that brings the Vigil clock to 4, at 04:10, with Rafa long gone, Salas and the thug come up through the garage with Encarna Morales Vega sedated in a wheelchair, and operate here until six. A cell still in the tower, or returning at that hour, finds them mid-preparation: the thug at the door, Salas with her gloves on. Getting Encarna off the table and down the stairs is carrying someone (the F11 roll, with no resistance) and earns ⚑{fe|+1|Salvar a Encarna de la transferencia}. If she reaches the street, there is no new Chimera and the clock starts over, though in the crypt five are already left. It counts as detected. Exits: the hallway (F7).
