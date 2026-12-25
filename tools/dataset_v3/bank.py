"""Hand-written sentences for dataset v3. Everything here is fictional.

BANK[ground][split][language] holds the sentences that state the deciding reason.
The training and test lists share no sentence, insurer, hospital, person or city.
Tamil and Hindi lines need a fluent reader's check before anyone relies on them:
docs/dataset-v3-language-review.csv lists each one with its English meaning.

Slots: {dx} illness, {past} earlier condition, {yrs} years, {wait} waiting period in months,
{gone} months completed, {doc}/{doc2} papers, {tx} treatment, {cap} limit in rupees, {adm} admission date,
{lapse} date cover ended, {hosp} hospital.
"""

BANK = {
"non_disclosure_proposal": {
 "train": {
  "en": [
   "The proposal form answered 'No' to every question on past illness, whereas the hospital papers show treatment for {past} for {yrs} years before that form was signed.",
   "Your history of {past} was known to you when you applied for this cover and it was not told to us.",
   "Had the {past} been declared at the time of proposal, the policy would have been issued on different terms or not at all.",
   "We find that a material fact, namely {past} under medication for {yrs} years, was left out of the application for insurance.",
   "The insured kept back information about {past} while filling in the health questionnaire.",
   "The answers given in the proposal regarding earlier hospital treatment do not match the {past} recorded by your family physician.",
   "The claim fails because the declaration of good health signed at the time of purchase made no mention of {past}.",
   "It has come to light that you were already taking medicines for {past}, a fact which the proposal form specifically asked about and which you did not reveal."],
  "ta": [
   ("பாலிசி எடுக்கும்போது நிரப்பிய முன்மொழிவுப் படிவத்தில் {past} பற்றி நீங்கள் தெரிவிக்கவில்லை.", "You did not tell us about {past} in the proposal form filled in when taking the policy."),
   ("{yrs} ஆண்டுகளாக {past} நோய்க்கு சிகிச்சை பெற்றதை விண்ணப்பத்தில் மறைத்ததால் இந்த கோரிக்கையை ஏற்க இயலாது.", "This claim cannot be accepted because treatment for {past} for {yrs} years was hidden in the application."),
   ("முந்தைய நோய்கள் குறித்த கேள்விக்கு 'இல்லை' என்று பதிலளித்துள்ளீர்கள், ஆனால் மருத்துவமனை ஆவணங்களில் {past} பதிவாகியுள்ளது.", "You answered 'No' to the question on past illnesses, but the hospital records show {past}.")],
  "hi": [
   ("पॉलिसी लेते समय भरे गए प्रस्ताव फॉर्म में आपने {past} की जानकारी नहीं दी थी।", "You did not give information about {past} in the proposal form filled in when taking the policy."),
   ("{yrs} वर्षों से चल रहे {past} के इलाज की बात आवेदन में छिपाई गई, इसलिए दावा स्वीकार नहीं किया जा सकता।", "Treatment for {past} going on for {yrs} years was hidden in the application, so the claim cannot be accepted."),
   ("पुरानी बीमारियों के प्रश्न पर आपने 'नहीं' लिखा, जबकि अस्पताल के कागज़ों में {past} दर्ज है।", "You wrote 'No' to the question on old illnesses, whereas the hospital papers record {past}.")]},
 "test": {
  "en": [
   "On comparing your signed application with the treating doctor's notes, we see that {past} had been diagnosed {yrs} years earlier and was never brought to our notice.",
   "The underwriter accepted the risk on the strength of a clean medical declaration that has turned out to be incorrect in respect of {past}.",
   "You were asked in question 7 whether you had ever been treated for {past} and the reply given was not true to your knowledge.",
   "Suppression of {past} at the time of buying the cover has deprived the company of the chance to assess the risk.",
   "The first consultation paper mentions {past} for the last {yrs} years, about which your application is silent.",
   "Because we were kept in the dark about your {past} when the contract was made, no liability arises under it."],
  "ta": [
   ("காப்பீடு வாங்கும் நேரத்தில் உங்களுக்கு {past} இருந்த உண்மையை எங்களிடம் கூறவில்லை என்பது மருத்துவக் குறிப்புகளில் இருந்து தெரிகிறது.", "The medical notes show that you did not tell us the fact that you had {past} at the time of buying the insurance."),
   ("சுகாதார அறிவிப்பில் {past} குறிப்பிடப்படாததே இந்த முடிவுக்குக் காரணம்.", "The reason for this decision is that {past} was not mentioned in the health declaration.")],
  "hi": [
   ("बीमा खरीदते समय आपको {past} होने की बात हमें नहीं बताई गई, यह डॉक्टर की पर्ची से पता चला।", "We were not told that you had {past} when buying the insurance; this came to light from the doctor's note."),
   ("स्वास्थ्य घोषणा में {past} का उल्लेख न होना ही इस निर्णय का कारण है।", "The absence of any mention of {past} in the health declaration is the reason for this decision.")]}},
"pre_existing_disease": {
 "train": {
  "en": [
   "The present admission for {dx} is a direct result of {past} which you have had since before the policy began.",
   "Our medical team is of the view that the ailment dates back to a period before the first policy was issued.",
   "The discharge summary records {past} for {yrs} years, which is longer than you have been insured with us.",
   "As the illness was present on the day cover started and {wait} months have not been completed, expenses on it are not admissible.",
   "The condition for which you were treated had its onset prior to inception of the policy.",
   "Investigation reports show long-standing {past}, and the current treatment is for its complication.",
   "Treatment relates to a disease that the patient already had when joining the scheme.",
   "Since {past} existed {yrs} years back, the complication now treated falls under the category of ailments that predate the insurance."],
  "ta": [
   ("பாலிசி தொடங்குவதற்கு முன்பே உங்களுக்கு {past} இருந்ததால் அதன் தொடர்பான செலவு தற்போது வழங்கப்படாது.", "Because you had {past} even before the policy began, expenses related to it will not be paid at present."),
   ("தற்போதைய சிகிச்சை {yrs} ஆண்டுகளாக உள்ள {past} நோயின் விளைவாகும்.", "The present treatment is the result of {past}, which has been there for {yrs} years."),
   ("இந்த நோய் காப்பீடு தொடங்கிய நாளுக்கு முன்பே இருந்தது என்று எங்கள் மருத்துவக் குழு கருதுகிறது.", "Our medical team considers that this illness was there before the day the insurance began.")],
  "hi": [
   ("पॉलिसी शुरू होने से पहले से ही आपको {past} था, इसलिए उससे जुड़ा खर्च अभी देय नहीं है।", "You already had {past} before the policy started, so the related expense is not payable now."),
   ("वर्तमान इलाज {yrs} वर्ष पुराने {past} का परिणाम है।", "The present treatment is a result of {past} that is {yrs} years old."),
   ("हमारे चिकित्सा दल के अनुसार यह बीमारी बीमा आरंभ होने की तारीख से पहले की है।", "According to our medical team, this illness is from before the date the insurance began.")]},
 "test": {
  "en": [
   "The {dx} now treated has been traced to {past} of {yrs} years' standing, that is, from a time when you were not insured by us.",
   "Medical literature and your own reports link this episode to {past} that was already there on day one of the cover.",
   "Going by the treating surgeon's certificate, symptoms had been continuing since well before the policy was taken.",
   "What has been treated is not a new illness but the progression of {past} carried into the policy.",
   "The scan findings are chronic in nature and could not have developed after the start of this insurance.",
   "Benefits for ailments carried over from the period before enrolment open only after {wait} months, and your {past} is one such ailment."],
  "ta": [
   ("நீங்கள் காப்பீட்டில் சேரும் முன்பிருந்தே {past} தொடர்ந்து வந்துள்ளது, இப்போதைய அனுமதி அதனால் ஏற்பட்டது.", "{past} has continued from before you joined the insurance, and the present admission arose from it."),
   ("ஸ்கேன் முடிவுகள் இது பழைய நோய் என்றும் பாலிசிக்கு முந்தையது என்றும் காட்டுகின்றன.", "The scan results show that this is an old illness and from before the policy.")],
  "hi": [
   ("बीमा में शामिल होने से पहले से {past} चला आ रहा था और मौजूदा भर्ती उसी के कारण हुई।", "{past} had been continuing from before joining the insurance, and the present admission happened because of it."),
   ("स्कैन रिपोर्ट से स्पष्ट है कि यह रोग पुराना है और पॉलिसी से पहले का है।", "It is clear from the scan report that this disease is old and from before the policy.")]}},
"waiting_period": {
 "train": {
  "en": [
   "Only {gone} months of cover were complete on the date of admission, against the {wait} months required for this procedure.",
   "The surgery for {dx} was carried out before {wait} months of continuous cover had passed.",
   "Benefits for {dx} become available after {wait} months from the start of the policy, and that date had not arrived.",
   "You are in the first {wait} months of the policy, during which this ailment is not payable.",
   "The policy was {gone} months old when the patient was admitted, so the specified period for the listed ailment is still running.",
   "The time-bound restriction of {wait} months on {dx} was in operation on the day of treatment.",
   "The request is premature as the listed surgery can be claimed only from the {wait}th month onwards.",
   "Your cover has not yet reached the {wait} months that the policy asks for before {dx} can be claimed."],
  "ta": [
   ("இந்த சிகிச்சைக்கு {wait} மாதங்கள் நிறைவடைந்திருக்க வேண்டும், ஆனால் அனுமதி நாளில் {gone} மாதங்களே முடிந்திருந்தன.", "{wait} months should have been completed for this treatment, but only {gone} months were over on the day of admission."),
   ("{dx} சிகிச்சைக்கான {wait} மாத காத்திருப்புக் காலம் இன்னும் முடியவில்லை.", "The {wait}-month waiting period for {dx} treatment is not yet over."),
   ("பாலிசி தொடங்கிய முதல் {wait} மாதங்களுக்குள் இந்த அறுவை சிகிச்சைக்கு பணம் வழங்கப்படாது.", "Money is not paid for this surgery within the first {wait} months from the start of the policy.")],
  "hi": [
   ("इस इलाज के लिए {wait} महीने पूरे होने चाहिए थे, जबकि भर्ती के दिन केवल {gone} महीने हुए थे।", "{wait} months should have been completed for this treatment, whereas only {gone} months had passed on the day of admission."),
   ("{dx} के लिए {wait} महीने की प्रतीक्षा अवधि अभी समाप्त नहीं हुई है।", "The {wait}-month waiting period for {dx} has not ended yet."),
   ("पॉलिसी शुरू होने के पहले {wait} महीनों में इस ऑपरेशन का भुगतान नहीं किया जाता।", "This operation is not paid for in the first {wait} months from the start of the policy.")]},
 "test": {
  "en": [
   "Counting from the first day of cover, the patient had finished {gone} of the {wait} months that must go by for {dx}.",
   "Had the operation taken place after {wait} months of unbroken renewal, it could have been considered.",
   "{dx} figures in the list of ailments for which nothing is payable until {wait} months are over.",
   "The date of surgery falls inside the {wait}-month window that applies to planned procedures of this kind.",
   "Your eligibility for this benefit opens at the end of {wait} months and you had completed {gone}.",
   "We are unable to consider {dx} at this stage of the policy, as cover for it starts later than the date on which you were admitted."],
  "ta": [
   ("{wait} மாதங்கள் தொடர்ந்து காப்பீடு இருந்த பின்னரே {dx} சிகிச்சைக்கு உரிமை கிடைக்கும், உங்களுக்கு {gone} மாதங்களே ஆகின்றன.", "The right to {dx} treatment comes only after {wait} months of continuous insurance; you have only {gone} months."),
   ("அறுவை சிகிச்சை நடந்த நாள் {wait} மாத கட்டுப்பாட்டுக் காலத்திற்குள் வருகிறது.", "The day of the surgery falls within the {wait}-month restricted period.")],
  "hi": [
   ("लगातार {wait} महीने बीमा रहने के बाद ही {dx} का लाभ मिलता है और आपके {gone} महीने ही हुए हैं।", "The benefit for {dx} is available only after {wait} months of continuous insurance and you have completed only {gone} months."),
   ("ऑपरेशन की तारीख {wait} महीने की रोक वाली अवधि के भीतर आती है।", "The date of the operation falls within the {wait}-month restricted period.")]}},
"hospitalisation_not_justified": {
 "train": {
  "en": [
   "The patient was stable throughout and the same treatment could have been given on an outpatient basis.",
   "The stay appears to have been mainly for tests and observation, with no active line of treatment.",
   "The vital signs recorded at admission were normal and did not call for inpatient care.",
   "Only oral medicines were given during the stay, which does not support the need for a bed in hospital.",
   "Our panel doctor finds no clinical reason for keeping the patient in {hosp} for this ailment.",
   "The records show an admission for evaluation purposes that could have been completed in the outpatient department.",
   "The severity of {dx} as documented did not require admission for more than 24 hours.",
   "The indoor case papers do not show any treatment that needed round-the-clock nursing."],
  "ta": [
   ("நோயாளியின் நிலை சீராக இருந்ததால் வெளிநோயாளியாகவே சிகிச்சை அளித்திருக்கலாம்.", "As the patient's condition was stable, treatment could have been given as an outpatient."),
   ("பரிசோதனைகளுக்காக மட்டுமே அனுமதிக்கப்பட்டதாக மருத்துவமனை பதிவுகள் காட்டுகின்றன.", "The hospital records show that the admission was only for tests."),
   ("மாத்திரைகள் மட்டுமே வழங்கப்பட்டதால் மருத்துவமனையில் தங்க வேண்டிய அவசியம் இல்லை.", "As only tablets were given, there was no need to stay in hospital.")],
  "hi": [
   ("मरीज़ की हालत स्थिर थी और यही इलाज ओपीडी में हो सकता था।", "The patient's condition was stable and the same treatment could have been done in the OPD."),
   ("अस्पताल के रिकॉर्ड बताते हैं कि भर्ती केवल जाँच के लिए की गई थी।", "The hospital records show that the admission was only for tests."),
   ("केवल गोलियाँ दी गईं, इसलिए अस्पताल में रहने की आवश्यकता नहीं थी।", "Only tablets were given, so there was no need to stay in hospital.")]},
 "test": {
  "en": [
   "On a reading of the nursing chart, nothing was done for the patient that a clinic visit would not have achieved.",
   "The patient walked in, was afebrile and had steady readings, and we cannot see why a bed was needed.",
   "Investigations took up the whole of the stay and all of them are available without being admitted.",
   "Two independent doctors who studied the papers agree that home care with tablets was sufficient for {dx}.",
   "The papers do not explain what emergency led to the patient being kept overnight at {hosp}.",
   "The line of management recorded is conservative and ordinarily followed in a doctor's consulting room."],
  "ta": [
   ("வீட்டிலிருந்தே மருந்து எடுத்துக் கொண்டிருந்தால் போதுமானது, மருத்துவமனை அனுமதி தேவைப்படவில்லை என மருத்துவர் கருத்து தெரிவித்துள்ளார்.", "The doctor has given the opinion that taking medicine at home would have been enough and hospital admission was not needed."),
   ("அனுமதிக்கப்பட்டபோது காய்ச்சலோ வேறு அவசர நிலையோ இல்லாததால் படுக்கை வசதி தேவைப்பட்டதற்கான காரணம் தெரியவில்லை.", "As there was no fever or other emergency at admission, the reason a bed was needed is not known.")],
  "hi": [
   ("डॉक्टर की राय है कि घर पर दवा लेना पर्याप्त था और भर्ती होने की ज़रूरत नहीं थी।", "The doctor's opinion is that taking medicine at home was sufficient and there was no need to be admitted."),
   ("भर्ती के समय न बुखार था न कोई आपात स्थिति, इसलिए बिस्तर की ज़रूरत का कारण समझ नहीं आता।", "At admission there was neither fever nor any emergency, so the reason for needing a bed is not understood.")]}},
"treatment_not_covered": {
 "train": {
  "en": [
   "{tx} is not one of the procedures for which this plan pays.",
   "The policy does not extend to {tx}, whatever the medical advice behind it.",
   "The benefit schedule of your plan has no provision for {tx}.",
   "Expenses on {tx} are outside what the policy promises to pay.",
   "The amount was spent on {tx}, a procedure not included in your plan's list of insured treatments.",
   "Your plan covers inpatient illness and accident, and {tx} is neither.",
   "We do not insure {tx} under this product.",
   "The bill is entirely for {tx}, for which there is no benefit under the plan chosen by you."],
  "ta": [
   ("உங்கள் திட்டத்தில் {tx} சிகிச்சைக்கு காப்பீடு இல்லை.", "There is no insurance for {tx} treatment in your plan."),
   ("{tx} இந்த பாலிசி செலவு வழங்கும் சிகிச்சைகளின் பட்டியலில் இடம்பெறவில்லை.", "{tx} is not in the list of treatments for which this policy pays."),
   ("முழுத் தொகையும் {tx} சிகிச்சைக்கானது, அதற்கு இந்தத் திட்டத்தில் பலன் எதுவும் இல்லை.", "The whole amount is for {tx} treatment, for which there is no benefit in this plan.")],
  "hi": [
   ("आपके प्लान में {tx} के लिए बीमा सुरक्षा नहीं है।", "There is no insurance cover for {tx} in your plan."),
   ("{tx} उन इलाजों की सूची में नहीं है जिनका खर्च यह पॉलिसी देती है।", "{tx} is not in the list of treatments whose cost this policy pays."),
   ("पूरी राशि {tx} की है, जिसके लिए इस योजना में कोई लाभ नहीं है।", "The whole amount is for {tx}, for which there is no benefit in this plan.")]},
 "test": {
  "en": [
   "You chose a basic plan, and {tx} is offered only under our higher variants.",
   "No part of the policy wording provides money for {tx}.",
   "The hospital has billed for {tx}, which this product was never designed to pay for.",
   "While your admission is genuine, the thing billed, {tx}, is not an insured benefit.",
   "{tx} does not appear anywhere in the table of benefits attached to your certificate.",
   "The scope of cover stops short of {tx}."],
  "ta": [
   ("நீங்கள் தேர்ந்தெடுத்த அடிப்படைத் திட்டம் {tx} செலவை ஏற்காது.", "The basic plan you chose does not accept the cost of {tx}."),
   ("சான்றிதழுடன் இணைக்கப்பட்ட பலன் அட்டவணையில் {tx} எங்கும் குறிப்பிடப்படவில்லை.", "{tx} is not mentioned anywhere in the benefit table attached to the certificate.")],
  "hi": [
   ("आपने जो बेसिक प्लान चुना है वह {tx} का खर्च नहीं उठाता।", "The basic plan you chose does not bear the cost of {tx}."),
   ("प्रमाणपत्र के साथ लगी लाभ तालिका में {tx} का कहीं उल्लेख नहीं है।", "{tx} is not mentioned anywhere in the benefit table attached to the certificate.")]}},
"amount_limited": {
 "train": {
  "en": [
   "The balance is not payable as your plan allows a maximum of {cap} for this procedure.",
   "You occupied a room costing more than your entitlement, so all associated charges have been scaled down in the same ratio.",
   "Gloves, syringes and other consumables in the bill have been removed from the payable amount.",
   "The surgeon's fee has been brought down to the reasonable and customary charge for your city, which is {cap}.",
   "Payment for {dx} stops at {cap} per policy year and the rest is to be borne by you.",
   "A co-payment share applies to your age band and has been taken off the bill.",
   "The remaining sum insured was only {cap}, and nothing beyond that can be paid.",
   "The difference relates to room charges above the daily ceiling of {cap}."],
  "ta": [
   ("இந்த சிகிச்சைக்கு உங்கள் திட்டத்தில் அதிகபட்சம் {cap} மட்டுமே வழங்கப்படும் என்பதால் மீதித் தொகை குறைக்கப்பட்டுள்ளது.", "The balance has been reduced because your plan gives a maximum of only {cap} for this treatment."),
   ("தகுதிக்கு மேற்பட்ட வாடகை கொண்ட அறையில் தங்கியதால் மற்ற கட்டணங்களும் அதே விகிதத்தில் குறைக்கப்பட்டன.", "As you stayed in a room with rent above your entitlement, other charges were also reduced in the same ratio."),
   ("கையுறை, ஊசி போன்ற பொருட்களின் விலை பில்லில் இருந்து கழிக்கப்பட்டுள்ளது.", "The price of items such as gloves and syringes has been deducted from the bill.")],
  "hi": [
   ("इस इलाज के लिए आपके प्लान में अधिकतम {cap} ही मिलते हैं, इसलिए बाकी राशि घटाई गई है।", "Your plan gives a maximum of only {cap} for this treatment, so the remaining amount has been reduced."),
   ("पात्रता से महँगे कमरे में रहने के कारण बाकी शुल्क भी उसी अनुपात में घटाए गए हैं।", "Because of staying in a room costlier than the entitlement, the other charges have also been reduced in the same ratio."),
   ("दस्ताने और सिरिंज जैसी वस्तुओं का मूल्य बिल से काट लिया गया है।", "The cost of items such as gloves and syringes has been cut from the bill.")]},
 "test": {
  "en": [
   "We pay up to {cap} for this kind of operation and your bill went past that figure.",
   "Because the suite you took was costlier than the class of room you are entitled to, the doctor's and theatre charges were cut in proportion.",
   "Items such as masks, cotton and admission kits are for the patient's account and account for the shortfall.",
   "The hospital charged above the agreed package rate of {cap}, and the excess has been left out.",
   "One-fifth of every bill is your own share under the plan, and that share explains the gap.",
   "Your yearly balance had come down to {cap} after an earlier claim, and that is all that was left to pay."],
  "ta": [
   ("இந்த வகை அறுவை சிகிச்சைக்கு {cap} வரை மட்டுமே நாங்கள் வழங்குவோம், உங்கள் பில் அதைத் தாண்டியுள்ளது.", "We give only up to {cap} for this type of surgery, and your bill has gone past that."),
   ("முந்தைய கோரிக்கைக்குப் பிறகு ஆண்டு இருப்பு {cap} ஆகக் குறைந்திருந்தது, அதுவே வழங்கப்பட்டது.", "After an earlier claim the yearly balance had come down to {cap}, and that is what was paid.")],
  "hi": [
   ("इस तरह के ऑपरेशन के लिए हम {cap} तक ही देते हैं और आपका बिल उससे अधिक है।", "We give only up to {cap} for this kind of operation and your bill is more than that."),
   ("पिछले दावे के बाद सालाना शेष राशि {cap} रह गई थी और वही दी गई है।", "After the previous claim the yearly balance was left at {cap}, and that is what has been given.")]}},
"documents_not_submitted": {
 "train": {
  "en": [
   "In spite of two reminders, the {doc} has not reached us.",
   "We are closing the file because the {doc} and the {doc2} are still awaited from you.",
   "The claim cannot be processed without the {doc}, which you have not sent.",
   "Our letters asking for the {doc} went unanswered for more than 30 days.",
   "The papers uploaded do not include the {doc}, and no explanation has been given for this.",
   "The hospital did not reply to our query on the {doc} within the time allowed.",
   "You sent only a photocopy of the {doc} although the original was called for.",
   "For want of the {doc}, we are unable to verify the treatment."],
  "ta": [
   ("இரண்டு முறை நினைவூட்டியும் {doc} எங்களுக்கு வந்து சேரவில்லை.", "Even after two reminders, the {doc} has not reached us."),
   ("{doc} இல்லாமல் கோரிக்கையை பரிசீலிக்க முடியாது, அதை நீங்கள் அனுப்பவில்லை.", "The claim cannot be examined without the {doc}, and you have not sent it."),
   ("நாங்கள் கேட்ட {doc} 30 நாட்களுக்குப் பிறகும் கிடைக்கவில்லை.", "The {doc} we asked for has not been received even after 30 days.")],
  "hi": [
   ("दो बार याद दिलाने के बाद भी {doc} हमें नहीं मिला।", "Even after two reminders, we have not received the {doc}."),
   ("{doc} के बिना दावे की जाँच नहीं हो सकती और आपने उसे नहीं भेजा है।", "The claim cannot be examined without the {doc}, and you have not sent it."),
   ("हमने जो {doc} माँगा था वह 30 दिन बाद भी नहीं आया।", "The {doc} we asked for has not come even after 30 days.")]},
 "test": {
  "en": [
   "The {doc} was asked for on three occasions and your file still does not have it.",
   "What you uploaded was unreadable, and a clear copy of the {doc} was never supplied.",
   "Until the {doc} is on record there is nothing on which we can assess the claim, and the last date for sending it is over.",
   "You told our helpline that the {doc} would be couriered, and it was not.",
   "The file is incomplete to this day: the {doc} and the {doc2} remain outstanding.",
   "Without sight of the {doc}, our assessor could not confirm the admission, and the matter was closed."],
  "ta": [
   ("மூன்று முறை கேட்டும் {doc} உங்கள் கோப்பில் இன்னும் சேர்க்கப்படவில்லை.", "Though asked for three times, the {doc} has still not been added to your file."),
   ("பதிவேற்றிய நகல் படிக்க முடியாத நிலையில் இருந்தது, தெளிவான {doc} பின்னர் வழங்கப்படவில்லை.", "The uploaded copy was unreadable, and a clear {doc} was not given later.")],
  "hi": [
   ("तीन बार माँगने पर भी {doc} आपकी फ़ाइल में नहीं जुड़ा है।", "Even after asking three times, the {doc} has not been added to your file."),
   ("अपलोड की गई प्रति पढ़ने योग्य नहीं थी और साफ़ {doc} बाद में नहीं दिया गया।", "The uploaded copy was not readable and a clear {doc} was not given later.")]}},
"policy_not_in_force": {
 "train": {
  "en": [
   "The renewal premium was not received by {lapse}, and there was no cover on the date of admission.",
   "Your policy ended on {lapse} and the hospital stay began after that.",
   "The cheque given for the premium was returned unpaid, so the cover stood cancelled from {lapse}.",
   "On the day the patient was admitted, no valid insurance existed with us.",
   "The policy had run out on {lapse} and was renewed only after the treatment was over.",
   "The member's name had been removed from the group cover with effect from {lapse}.",
   "The grace period for paying the premium closed on {lapse} without payment.",
   "Treatment was taken during the gap between the old policy and the new one."],
  "ta": [
   ("புதுப்பித்தல் பிரீமியம் {lapse} வரை செலுத்தப்படாததால் அனுமதி நாளில் காப்பீடு இல்லை.", "As the renewal premium was not paid by {lapse}, there was no insurance on the day of admission."),
   ("உங்கள் பாலிசி {lapse} அன்று முடிவடைந்தது, சிகிச்சை அதன் பிறகே நடந்தது.", "Your policy ended on {lapse}, and the treatment took place only after that."),
   ("பிரீமியத்திற்கான காசோலை திரும்பியதால் {lapse} முதல் பாலிசி ரத்தானது.", "As the premium cheque was returned, the policy was cancelled from {lapse}.")],
  "hi": [
   ("नवीनीकरण का प्रीमियम {lapse} तक नहीं मिला, इसलिए भर्ती के दिन बीमा चालू नहीं था।", "The renewal premium was not received by {lapse}, so the insurance was not running on the day of admission."),
   ("आपकी पॉलिसी {lapse} को समाप्त हो गई थी और इलाज उसके बाद हुआ।", "Your policy had ended on {lapse} and the treatment happened after that."),
   ("प्रीमियम का चेक लौट आने से पॉलिसी {lapse} से रद्द हो गई थी।", "Because the premium cheque was returned, the policy had been cancelled from {lapse}.")]},
 "test": {
  "en": [
   "Our system shows the last paid-up day as {lapse}, which is earlier than the day you entered hospital.",
   "You had stopped paying instalments, and protection under the plan came to an end on {lapse}.",
   "Your employer took you off the staff scheme from {lapse}, before this illness occurred.",
   "The cover was bought after the patient had already been admitted.",
   "No premium stood to your credit for the month in which the treatment took place.",
   "The certificate you enclosed is for a term that closed on {lapse}, and no fresh term had begun by the time of admission."],
  "ta": [
   ("தவணைகள் நிறுத்தப்பட்டதால் {lapse} அன்றே பாதுகாப்பு முடிந்துவிட்டது.", "As the instalments were stopped, the protection ended on {lapse} itself."),
   ("நோயாளி மருத்துவமனையில் சேர்ந்த பிறகே காப்பீடு வாங்கப்பட்டது.", "The insurance was bought only after the patient had joined the hospital.")],
  "hi": [
   ("किश्तें रुक जाने के कारण {lapse} को ही सुरक्षा समाप्त हो गई थी।", "Because the instalments stopped, the protection had ended on {lapse} itself."),
   ("मरीज़ के अस्पताल में भर्ती होने के बाद बीमा खरीदा गया था।", "The insurance was bought after the patient had been admitted to hospital.")]}},
"excluded_by_clause": {
 "train": {
  "en": [
   "The injury happened while the patient was under the influence of alcohol, a situation the policy keeps out by name.",
   "Injuries from adventure sports are shut out by the policy, and this injury was suffered while paragliding.",
   "The policy permanently leaves out self-inflicted injury, and the case sheet describes this as one.",
   "Admission was to an unregistered nursing home, and the policy names such places among those it will not pay for.",
   "The patient was hurt while taking part in a street fight, an event on the permanent list of things this policy does not answer for.",
   "The accident took place during a motor race, which is a named exception in your policy.",
   "Expenses arising out of war-like operations are kept out, and the injury is attributed to one.",
   "The injury was suffered in a professional boxing match, and your policy expressly shuts out professional sport."],
  "ta": [
   ("மது அருந்திய நிலையில் ஏற்பட்ட காயம் என்பதால் பாலிசியின் விலக்குப் பட்டியலின்படி பணம் வழங்க இயலாது.", "As the injury occurred under the influence of alcohol, money cannot be paid according to the policy's exclusion list."),
   ("சாகச விளையாட்டில் ஏற்பட்ட காயங்களை இந்த பாலிசி வெளிப்படையாக விலக்குகிறது.", "This policy expressly excludes injuries suffered in adventure sports."),
   ("தொழில்முறை விளையாட்டுப் போட்டியில் ஏற்பட்ட காயம் உங்கள் பாலிசியில் நிரந்தர விலக்காகும்.", "Injury suffered in a professional sports contest is a permanent exclusion in your policy.")],
  "hi": [
   ("चोट शराब के नशे में लगी थी और पॉलिसी की अपवाद सूची में ऐसी चोट शामिल है।", "The injury was suffered while drunk, and such an injury is included in the policy's list of exceptions."),
   ("साहसिक खेलों में लगी चोट को यह पॉलिसी स्पष्ट रूप से बाहर रखती है।", "This policy clearly keeps out injuries suffered in adventure sports."),
   ("पेशेवर खेल प्रतियोगिता में लगी चोट आपकी पॉलिसी में स्थायी अपवाद है।", "Injury suffered in a professional sports contest is a permanent exception in your policy.")]},
 "test": {
  "en": [
   "The police report says the rider was drunk, and the contract carves out exactly that circumstance.",
   "The fall occurred on a trekking expedition with ropes, an activity the wording lists among its permanent exceptions.",
   "The place of treatment is on the company's published list of hospitals from which bills are never accepted.",
   "Harm caused by a person to himself or herself is set apart in the contract, and the casualty note records it as such.",
   "The injury was sustained while committing a breach of law, and the wording bars payment in that event.",
   "The policy has a standing bar on treatment by a family member, and the operating surgeon is your spouse."],
  "ta": [
   ("வாகனம் ஓட்டியவர் குடிபோதையில் இருந்ததாக காவல்துறை அறிக்கை கூறுகிறது, அத்தகைய நிகழ்வு ஒப்பந்தத்தில் விலக்கப்பட்டுள்ளது.", "The police report says the driver was drunk, and such an event is excluded in the contract."),
   ("குடும்ப உறுப்பினரான மருத்துவர் அளித்த சிகிச்சைக்கு இந்த பாலிசியில் நிரந்தரத் தடை உள்ளது.", "This policy has a permanent bar on treatment given by a doctor who is a family member.")],
  "hi": [
   ("पुलिस रिपोर्ट के अनुसार चालक नशे में था और अनुबंध ऐसी घटना को बाहर रखता है।", "According to the police report the driver was drunk, and the contract keeps out such an event."),
   ("परिवार के सदस्य डॉक्टर द्वारा किए गए इलाज पर इस पॉलिसी में स्थायी रोक है।", "This policy has a permanent bar on treatment done by a doctor who is a family member.")]}},
"fraud_misrepresentation": {
 "train": {
  "en": [
   "The hospital has confirmed in writing that the bills you sent were not issued by it.",
   "The dates on the discharge card were altered after it was issued.",
   "Our field visit found that the patient named in the claim was at work on the days shown as admission.",
   "The pharmacy bills carry serial numbers that belong to another customer.",
   "The same set of bills has already been used to collect money from another insurer.",
   "The doctor whose signature appears on the papers has denied treating the patient.",
   "The bill was inflated with charges for an implant that was never used.",
   "The person who was treated is not the person insured, although your identity card was shown at the counter."],
  "ta": [
   ("நீங்கள் அனுப்பிய பில்கள் தங்களால் வழங்கப்படவில்லை என்று மருத்துவமனை எழுத்துப்பூர்வமாக உறுதிப்படுத்தியுள்ளது.", "The hospital has confirmed in writing that the bills you sent were not issued by them."),
   ("டிஸ்சார்ஜ் அட்டையில் உள்ள தேதிகள் பின்னர் திருத்தப்பட்டுள்ளன.", "The dates on the discharge card have been altered later."),
   ("அனுமதி நாட்களாகக் காட்டப்பட்ட தினங்களில் நோயாளி பணியில் இருந்தது விசாரணையில் தெரியவந்தது.", "The inquiry found that the patient was at work on the days shown as days of admission.")],
  "hi": [
   ("अस्पताल ने लिखित में पुष्टि की है कि आपके भेजे बिल उसने जारी नहीं किए।", "The hospital has confirmed in writing that it did not issue the bills you sent."),
   ("डिस्चार्ज कार्ड की तारीखें बाद में बदली गई हैं।", "The dates on the discharge card were changed later."),
   ("जाँच में पता चला कि भर्ती बताए गए दिनों में मरीज़ काम पर था।", "The inquiry found that the patient was at work on the days stated as admission.")]},
 "test": {
  "en": [
   "The laboratory has told us that no sample was ever received in the patient's name.",
   "The room shown as occupied by the patient was under repair during the whole of that week.",
   "The receipt has been overwritten to turn a smaller figure into the one claimed.",
   "Someone else's X-ray films were sent in as those of the insured.",
   "The hospital's registration number on the bill belongs to a clinic that shut down two years ago.",
   "Cash memos from three different shops are in one handwriting, and none of the shops could be traced."],
  "ta": [
   ("நோயாளியின் பெயரில் எந்த மாதிரியும் பெறப்படவில்லை என்று ஆய்வகம் எங்களிடம் தெரிவித்துள்ளது.", "The laboratory has told us that no sample was received in the patient's name."),
   ("ரசீதில் இருந்த சிறிய தொகை பெரிய தொகையாகத் திருத்தி எழுதப்பட்டுள்ளது.", "The small amount on the receipt has been overwritten as a larger one.")],
  "hi": [
   ("प्रयोगशाला ने हमें बताया है कि मरीज़ के नाम से कोई नमूना मिला ही नहीं।", "The laboratory has told us that no sample was ever received in the patient's name."),
   ("रसीद पर लिखी छोटी रकम को बदलकर बड़ी रकम कर दिया गया है।", "The small amount written on the receipt has been changed to a larger one.")]}},
}

# Clause wording quoted in letters. The gold clause is the number and the quoted wording together when both are
# printed side by side, or the reference alone when the letter gives no wording.
CLAUSES = {
"non_disclosure_proposal": {
 "train": ["The policy shall be void in the event of any untrue or incorrect statement in the proposal", "All facts material to the risk must be stated in the application", "Concealment of any material particular shall relieve the Company of liability"],
 "test": ["This contract rests on the truth of the answers given by the proposer", "Any misdescription of health in the application forfeits all benefit"]},
"pre_existing_disease": {
 "train": ["Any condition diagnosed or treated within 48 months before the first policy is covered only after 36 months", "Ailments existing at commencement are payable after the stated period of continuous cover", "Complications of a condition present before inception are treated as part of that condition"],
 "test": ["Illness with signs or symptoms before the first commencement date is deferred", "Conditions known on the date of enrolment are admissible after three claim-free renewals"]},
"waiting_period": {
 "train": ["Expenses on the listed ailments are payable only after the stated number of months", "No claim is payable for the surgeries named in Table B in the initial months of cover", "The specified ailments become eligible on completion of continuous cover as stated in the Schedule"],
 "test": ["Planned procedures shown in Annexure II open for benefit in the later policy years", "For the conditions below, the insurer's liability begins at the end of the deferred term"]},
"hospitalisation_not_justified": {
 "train": ["Hospitalisation means admission for a minimum of 24 consecutive hours for treatment that cannot be given as an outpatient", "Inpatient care must be medically necessary and advised by a Medical Practitioner", "Admission primarily for diagnostics or evaluation is not payable"],
 "test": ["Medically necessary stay means one that a prudent doctor would order for the severity recorded", "Observation, rest and routine investigation do not amount to inpatient treatment"]},
"treatment_not_covered": {
 "train": ["Benefits are payable only for treatments set out in the Schedule of Benefits", "Day-care procedures are limited to those listed in Annexure I", "The Company pays for the inpatient procedures described in Part C"],
 "test": ["Cover applies to the items in the benefit table and to no other", "Optional benefits are payable only where shown as opted in the certificate"]},
"amount_limited": {
 "train": ["Room rent is payable up to 1% of the Sum Insured per day", "The Company's liability for each listed procedure shall not exceed the sub-limit shown", "Associated medical expenses shall be reduced in proportion to the eligible room category"],
 "test": ["Reimbursement shall follow the package rate agreed with the network provider", "The insured bears the stated percentage of each admissible claim"]},
"documents_not_submitted": {
 "train": ["Original bills and the discharge summary must be filed within 30 days of discharge", "The insured shall provide any further paper reasonably required by the Company", "Claims without the documents listed in Section 7 shall not be processed"],
 "test": ["The onus of furnishing proof of loss rests on the claimant", "Queries raised by the assessor must be answered within 15 days"]},
"policy_not_in_force": {
 "train": ["No benefit is payable for treatment taken when the premium is unpaid", "Cover ceases at midnight on the last day of the policy period", "A grace period of 30 days is allowed for renewal and no cover is available during it"],
 "test": ["The insurer is on risk only for the term for which premium has been realised", "Membership ends on the day the employee leaves the scheme"]},
"excluded_by_clause": {
 "train": ["The Company shall not pay for injury under the influence of alcohol or drugs, self-injury or hazardous activity", "Treatment outside India or at an unrecognised provider is a permanent exclusion", "The following are permanently excluded from the scope of this policy"],
 "test": ["General exceptions: breach of law, intoxication, professional or adventure sport", "No payment shall be made for services by a relative or a delisted provider"]},
"fraud_misrepresentation": {
 "train": ["If any claim is supported by a false statement or device, all benefits shall be forfeited", "Any forged or altered document makes the claim void", "The Company may cancel the policy where a claim is dishonest in any respect"],
 "test": ["Use of untrue papers to obtain a benefit ends the insurer's obligation", "A claimant who seeks more than is honestly due loses the whole"]},
}

# Sentences that mention another possible ground but are plainly not the reason. Tagged so they are never used
# on a letter whose real reason is that ground.
DECOYS = {
 "train": [
  ("pre_existing_disease", "Although the case sheet also mentions a long-standing complaint, that has not been held against you."),
  ("documents_not_submitted", "All the papers called for in our earlier letter have since been received."),
  ("policy_not_in_force", "Your premium is up to date and the policy was running on the date of admission."),
  ("waiting_period", "The initial 30-day period is over and is not in question here."),
  ("amount_limited", "Had the claim been payable, room rent would have been subject to the usual daily limit."),
  ("fraud_misrepresentation", "We make no allegation of any wrongdoing on your part."),
  ("hospitalisation_not_justified", "The need for admission is not disputed."),
  ("non_disclosure_proposal", "We have no quarrel with the answers in your proposal form."),
  ("treatment_not_covered", "The procedure as such is one that the plan does pay for."),
  ("excluded_by_clause", "None of the general exceptions in the policy is being invoked."),
 ],
 "test": [
  ("pre_existing_disease", "A question was raised about an older ailment, and our doctor has cleared it."),
  ("documents_not_submitted", "The file was treated as complete once your second envelope arrived."),
  ("policy_not_in_force", "We confirm that instalments were paid on time and the contract was live."),
  ("waiting_period", "You have been with us long enough for the time-bound conditions to have run their course."),
  ("amount_limited", "The question of ceilings and sharing of cost therefore does not come up."),
  ("fraud_misrepresentation", "The investigator's visit to the hospital did not bring out anything adverse."),
  ("hospitalisation_not_justified", "It is accepted that the patient had to be kept in the ward."),
  ("non_disclosure_proposal", "The health questionnaire filled in by you was checked and found to be in order."),
  ("treatment_not_covered", "This operation does figure in your table of benefits."),
  ("excluded_by_clause", "The list of permanent exceptions was looked at and does not apply."),
 ]}

INSURERS = {
 "train": ["Suraksha General Insurance", "Arogya Bharat Health Insurance", "Kaveri Health Insurance", "Navjeevan General Insurance", "Sahyadri Health Assurance", "Ganga Mutual General Insurance", "Deccan Care Health Insurance", "Himalaya Health Insurance", "Vindhya General Insurance", "Nilgiri Health Co.", "Konark General Insurance", "Sindhu Health Assurance"],
 "test": ["Malabar Shield Health", "Satpura General Insurance", "Chambal Health Assurance", "Aravalli Mutual Insurance", "Brahmaputra Care Insurance", "Palar Health Protection"]}
TPAS = {"train": ["MedSetu TPA Services", "Sanjeevan Health TPA", "Prayas Claims TPA", "CareBridge TPA"],
        "test": ["Dhanvi Claims Administrators", "Udaan Health TPA", "Nirmay TPA Desk"]}
HOSPITALS = {"train": ["Shanti Nursing Home", "Lotus Multispeciality Hospital", "Sri Balaji Care Hospital", "Green Valley Hospital", "City Trauma Centre", "Annai Hospital"],
             "test": ["Riverbank Hospital", "Mithila Medical Centre", "Seva Sadan Clinic", "Harbour View Hospital"]}
CITIES = {"train": ["Madurai", "Nagpur", "Guwahati", "Ranchi", "Vijayawada", "Mysuru", "Bhubaneswar", "Dehradun", "Siliguri", "Thrissur", "Salem", "Kanpur", "Indore", "Vellore", "Patna"],
          "test": ["Tiruchirappalli", "Jabalpur", "Kozhikode", "Udaipur", "Cuttack", "Erode", "Gorakhpur"]}
PEOPLE = {"train": ["R. Selvam", "Anita Deshmukh", "Mohd. Irfan", "Lakshmi Narayanan", "Suresh Patil", "Kavitha Raman", "Joseph Mathew", "Pooja Verma", "Harpreet Singh", "Bimal Das", "S. Fathima", "Deepak Joshi"],
          "test": ["K. Muthulakshmi", "Rakesh Tiwari", "Ayesha Begum", "Thomas Kurian", "Nandini Rao", "G. Arumugam", "Sunita Yadav"]}

GENERAL_DX = {"train": ["acute appendicitis", "dengue fever", "osteoarthritis of the right knee", "gallstone disease", "acute coronary syndrome", "fracture of the left femur", "viral pneumonia", "renal calculi", "ischaemic stroke", "breast carcinoma", "typhoid fever", "diabetic foot ulcer"],
              "test": ["acute pancreatitis", "lumbar disc prolapse", "triple vessel disease", "cellulitis of the right leg", "enteric fever", "chronic kidney disease stage 5", "perianal abscess", "deep vein thrombosis", "chikungunya", "bacterial meningitis"]}
# Milder illnesses, so "could have been treated as an outpatient" makes sense.
MILD_DX = {"train": ["viral fever", "acute gastritis", "urinary tract infection", "migraine", "upper respiratory infection", "vertigo"],
           "test": ["acute bronchitis", "gastroenteritis", "low back pain", "sinusitis", "allergic rash"]}
INJURY_DX = {"train": ["fracture of the right clavicle", "head injury", "soft tissue injury of the leg", "fracture of the left wrist"],
             "test": ["fracture of the tibia", "dislocated shoulder", "laceration of the scalp"]}
# (illness, waiting period in months)
WAIT_DX = {"train": [("cataract", 24), ("inguinal hernia", 24), ("total knee replacement", 36), ("piles", 24), ("kidney stones", 24), ("maternity admission", 24)],
           "test": [("uterine fibroids", 24), ("deviated nasal septum", 24), ("hip replacement", 36), ("varicose veins", 24)]}
# (illness, treatment that the plan does not pay for)
TREATMENTS = {"train": [("myopia", "LASIK eye surgery"), ("infertility", "IVF treatment"), ("knee osteoarthritis", "stem cell injection"), ("chronic sinusitis", "home nebuliser therapy"), ("dental caries", "root canal treatment"), ("hearing loss", "an external hearing aid"), ("alopecia", "hair restoration")],
              "test": [("sleep apnoea", "a CPAP machine"), ("scoliosis", "an external brace"), ("missing teeth", "dental implants"), ("age-related macular degeneration", "an experimental gene therapy"), ("facial scar", "cosmetic laser resurfacing")]}
PAST = {"train": ["hypertension", "type 2 diabetes", "bronchial asthma", "hypothyroidism", "heart valve disorder", "chronic kidney impairment"],
        "test": ["epilepsy", "rheumatoid arthritis", "chronic hepatitis B", "COPD", "ischaemic heart disease"]}
DOCS = {"train": ["discharge summary", "itemised hospital bill", "indoor case papers", "original payment receipt", "first consultation paper", "implant sticker"],
        "test": ["operation theatre notes", "pharmacy invoice", "cancelled cheque", "medico-legal certificate", "nursing record"]}
