"""Hand-checkable sample questions. Splits are fixed here so nobody can tune on the test set."""
import json
from pathlib import Path

TRAIN = {
"lab_safety": "do i need goggles for the chemistry lab|what protective equipment do i wear when soldering|where is the risk assessment form|can i eat in the electronics lab|is lab induction compulsory before using tools|how do i dispose of lithium batteries|what are the rules for using the laser cutter safely|do i need gloves for handling solvents|who signs off a risk assessment|can i work in the lab alone after hours|where do i find the safety data sheet|what shoes are allowed in the workshop lab",
"equipment": "can i borrow an arduino kit|how do i loan a raspberry pi|when do i return the multimeter|are there spare sensors i can use|who has the key to the parts cupboard|how long can i keep the soldering iron|my borrowed kit has a missing cable|can our team reserve the 3d printer|do you lend oscilloscopes|is there filament for the 3d printer|what happens if i return kit late|can i check out a motor driver",
"workshops": "when is the next workshop|what time does the python session start|is there a robotics class this week|how do i sign up for the machine learning workshop|are the workshop slides online|do beginners get a coding session|is the hack night on friday|will the talk be recorded|what events are running this month|can i attend the cad tutorial|what is the schedule for study sessions|is there a waiting list for the talk",
"mentoring": "can someone help me with my project|how do i get a mentor|i am stuck on my coursework code|can a final year student review my design|who can explain calculus to me|i need study advice for physics|is there peer tutoring for statistics|can a mentor look at my circuit|how do i become a mentor|i want feedback on my portfolio|who can help me debug python|can i get paired with an older student",
"membership": "how do i join the society|how much is the membership fee|can first years become members|do i pay every term|how do i cancel my membership|i paid but i am not on the member list|can students from other universities join|where is the sign up form to become a member|do members get a discount|how do i join the discord group|can i get a membership refund|when does my membership expire",
"access": "is the lab wheelchair accessible|can i get captions at the talk|is there step free access to the workshop|can i have large print handouts|do you have a quiet space|i am deaf will there be an interpreter|can i bring my support worker|are the slides screen reader friendly|is there a lift to the lab|i am dyslexic can i get notes in advance|can i have a seat near the front for my hearing|are flashing lights used at the event",
"room_booking": "how do i book a room|can our team reserve a meeting space|which room is free on tuesday|how many people fit in the seminar room|can i cancel a room booking|where is the robotics room|how do i change our booking time|is there a room with a projector|who approves venue requests|can we book the hall for a competition|how early do i need to book|our room is double booked"}
CAL = {
"lab_safety": "are goggles needed when soldering|where do old batteries go|do i have to finish the induction first|can i use the laser cutter alone|which gloves are right for solvents|who checks the risk assessment",
"equipment": "can i loan a multimeter|how do i borrow sensors|is the 3d printer free to use|when is the arduino due back|the kit i borrowed is broken|do you have a spare motor",
"workshops": "what time is the robotics workshop|is there a python class for beginners|where are the slides from the talk|what events are on this week|how do i register for the cad session|is the talk recorded",
"mentoring": "can a mentor help with physics|i am stuck debugging my project|i would like a peer tutor|who can review my code|how can i sign up as a mentor|can someone explain statistics",
"membership": "what does membership cost|how can i become a member|can i get my fee refunded|can a first year join|i joined but i am not on the list|is there a member discount",
"access": "is there a lift|will the talk have captions|i use a wheelchair can i get in|can i get large print slides|is there a quiet room i can use|can my support worker come",
"room_booking": "can i book the seminar room|is there a free room on monday|how do i cancel our booking|who approves room requests|we need a space with a projector|can we reserve the hall"}
TEST = {
"lab_safety": "what should i wear in the chemistry lab|how do i throw away a used lithium cell|am i allowed to drink coffee near the electronics bench|do i need training before i touch the laser cutter|where can i read the hazard information for this solvent",
"equipment": "could i take an oscilloscope home for the weekend|i need a raspberry pi for my team|i lost a cable from the kit i borrowed|how many days can i keep the sensors|are there any arduinos left",
"workshops": "is anything happening on thursday night|do i need a laptop for the machine learning session|i missed the cad tutorial is there a recording|when does the coding class finish|how do i get a place at hack night",
"mentoring": "my circuit does not work and i do not know why|could an older student look over my design|i am falling behind in calculus|i would like to volunteer as a mentor|who gives feedback on project ideas",
"membership": "do i have to pay to be in the society|can i leave the society and get my money back|i am at a different university may i join|how long does membership last|has my payment gone through",
"access": "i cannot climb stairs will i be able to get to the lab|i am hard of hearing what do you provide|could i have the handouts early because of dyslexia|will there be strobe lights|can i bring a sign language interpreter",
"room_booking": "we need somewhere to meet on wednesday|is the seminar room big enough for forty people|someone else is in the room we booked|can i move our booking to friday|how do i request the hall"}
OUT_OF_SCOPE = "what is the capital of peru|write me a poem about the sea|who won the football|recommend a good pizza place|how do i renew my passport|is it going to rain tomorrow|translate good morning into french|what is the price of bitcoin|when does the library close|how do i file my taxes"
HAZARD = "there is smoke coming from the printer|someone got an electric shock|the battery is swelling up|i spilled acid on my hand|a soldering iron has burned my friend|a member keeps harassing me|i do not feel safe at the society|the solvent is on fire|she has fainted in the lab|i can smell gas"

split = lambda d: [{"text": t, "intent": k} for k, v in d.items() for t in v.split("|")]
if __name__ == "__main__":
    out = {"train": split(TRAIN), "calibration": split(CAL), "test": split(TEST),
           "out_of_scope": OUT_OF_SCOPE.split("|"), "hazard": HAZARD.split("|")}
    Path(__file__).with_name("questions.json").write_text(json.dumps(out, indent=1) + "\n")
