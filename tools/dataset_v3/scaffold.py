"""Letter wording around the deciding sentence, English, Tamil and Hindi. Train and test wording differ.

Regional entries are (text, English meaning) pairs so they can go on the review sheet.
"""

INTRO = {
 "train": ["We write with reference to the above.", "This has reference to the papers sent by you.", "Thank you for writing to us.", "We have completed our examination of the file."],
 "test": ["Your file came up before our assessment committee this week.", "Kindly refer to our telephone conversation.", "The undersigned has been directed to convey the following."]}
VERDICT = {  # never the reason sentence: they give the outcome only
 "train": ["We therefore regret our inability to honour the claim.", "The claim accordingly stands repudiated.", "Hence we are unable to make any payment.", "The file has been closed as 'No Claim'.", "We regret that the claim is inadmissible."],
 "test": ["In view of this, our liability is denied.", "The request is turned down.", "Nothing is payable to you in this matter.", "We are treating the matter as closed without payment."]}
VERDICT_PARTIAL = {
 "train": ["The remaining amount is disallowed.", "The balance has been deducted from the settlement.", "We regret that no further payment can be made."],
 "test": ["What is left over is for you to bear.", "The unpaid portion will not be taken up again."]}
FILLER = {
 "train": ["The papers were studied by our medical officer.", "We have also taken note of the points in your e-mail.", "The hospital's reply to our queries is on record.", "You are a valued customer and we wish the patient a speedy recovery.", "The matter was examined twice before this decision was taken.",
           "The decision has the approval of the competent authority."],
 "test": ["An external doctor went through the reports at our request.", "Your agent was also consulted before this communication.", "This has been examined in the light of the wording issued to you.", "We are sorry for the time taken in coming back to you.", "The regional office has concurred."]}
CLOSING = {
 "train": ["If you are not satisfied, you may write to our Grievance Officer and thereafter to the Insurance Ombudsman.", "You may ask for a review within 30 days with fresh evidence.", "This decision is without prejudice to the other terms of the policy."],
 "test": ["Any representation against this may be sent to the nodal officer, and you also have the option of approaching the Ombudsman.", "Should you hold any paper that changes the position, please let us have it.", "All rights are reserved."]}
CLAUSE_LEAD = {"train": ["Please refer to {c}.", "The relevant wording is {c}.", "We draw your attention to {c}."],
               "test": ["The matter is governed by {c}.", "Kindly read {c}.", "You will find this in {c}."]}

REGIONAL = {
"ta": {
 "train": {
  "greet": [("அன்புடையீர்,", "Dear Sir or Madam,")],
  "intro": [("உங்கள் கோரிக்கை தொடர்பான ஆவணங்களை நாங்கள் பரிசீலித்தோம்.", "We examined the papers relating to your claim."), ("நீங்கள் அனுப்பிய விவரங்கள் கிடைத்தன.", "We received the details you sent.")],
  "verdict": [("எனவே உங்கள் கோரிக்கை நிராகரிக்கப்படுகிறது.", "Therefore your claim is rejected."), ("ஆகவே எங்களால் பணம் வழங்க இயலவில்லை.", "Hence we are unable to pay.")],
  "partial": [("மீதித் தொகையை வழங்க இயலாது.", "The remaining amount cannot be paid.")],
  "decoy": [("documents_not_submitted", "தேவையான அனைத்து ஆவணங்களும் கிடைத்துவிட்டன.", "All the required papers have been received."), ("policy_not_in_force", "அனுமதி நாளில் உங்கள் பாலிசி நடப்பில் இருந்தது.", "Your policy was running on the day of admission."), ("fraud_misrepresentation", "உங்கள் மீது எந்தத் தவறும் சுமத்தப்படவில்லை.", "No wrongdoing is alleged against you.")],
  "closing": [("இந்த முடிவில் உடன்பாடு இல்லை என்றால் எங்கள் குறைதீர்ப்பு அதிகாரிக்கு எழுதலாம்.", "If you do not agree with this decision, you may write to our grievance officer.")],
  "summary": [("சுருக்கம்: உங்கள் கோரிக்கை ஏற்கப்படவில்லை; விவரங்கள் மேலே ஆங்கிலத்தில் உள்ளன.", "Summary: your claim is not accepted; details are above in English.")]},
 "test": {
  "greet": [("மதிப்பிற்குரிய வாடிக்கையாளருக்கு,", "To our respected customer,")],
  "intro": [("உங்கள் விண்ணப்பம் குறித்து எங்கள் குழு முடிவு எடுத்துள்ளது.", "Our team has taken a decision on your application.")],
  "verdict": [("இதனால் இந்த விண்ணப்பத்திற்கு அனுமதி மறுக்கப்படுகிறது.", "Because of this, approval is refused for this application.")],
  "partial": [("மீதமுள்ள கட்டணத்தை நீங்களே செலுத்த வேண்டும்.", "You must pay the remaining charge yourself.")],
  "decoy": [("documents_not_submitted", "உங்கள் கோப்பு முழுமையாக உள்ளது.", "Your file is complete."), ("policy_not_in_force", "தவணைகள் சரியான நேரத்தில் செலுத்தப்பட்டுள்ளன.", "The instalments were paid on time."), ("excluded_by_clause", "நிரந்தர விலக்குகள் எதுவும் இங்கு பொருந்தாது.", "None of the permanent exclusions applies here.")],
  "closing": [("கூடுதல் விளக்கத்திற்கு எங்கள் கிளை அலுவலகத்தை அணுகவும்.", "Please approach our branch office for further explanation.")],
  "summary": [("குறிப்பு: இது உங்கள் கோரிக்கை பற்றிய இறுதிப் பதில்; முழு விவரம் ஆங்கிலப் பகுதியில் உள்ளது.", "Note: this is the final reply on your claim; full details are in the English part.")]}},
"hi": {
 "train": {
  "greet": [("महोदय/महोदया,", "Sir or Madam,")],
  "intro": [("हमने आपके दावे से जुड़े कागज़ों की जाँच की है।", "We have examined the papers relating to your claim."), ("आपके भेजे विवरण हमें मिल गए हैं।", "We have received the details you sent.")],
  "verdict": [("अतः आपका दावा अस्वीकार किया जाता है।", "Therefore your claim is rejected."), ("इसलिए हम भुगतान करने में असमर्थ हैं।", "Hence we are unable to pay.")],
  "partial": [("शेष राशि नहीं दी जा सकती।", "The remaining amount cannot be given.")],
  "decoy": [("documents_not_submitted", "सभी ज़रूरी कागज़ हमें मिल चुके हैं।", "We have received all the necessary papers."), ("policy_not_in_force", "भर्ती के दिन आपकी पॉलिसी चालू थी।", "Your policy was running on the day of admission."), ("fraud_misrepresentation", "आप पर किसी गड़बड़ी का आरोप नहीं है।", "You are not accused of any irregularity.")],
  "closing": [("यदि आप इस निर्णय से सहमत नहीं हैं तो हमारे शिकायत अधिकारी को लिख सकते हैं।", "If you do not agree with this decision, you may write to our grievance officer.")],
  "summary": [("सारांश: आपका दावा स्वीकार नहीं हुआ है; विवरण ऊपर अंग्रेज़ी में है।", "Summary: your claim has not been accepted; details are above in English.")]},
 "test": {
  "greet": [("आदरणीय ग्राहक,", "Respected customer,")],
  "intro": [("आपके आवेदन पर हमारी टीम ने निर्णय ले लिया है।", "Our team has taken a decision on your application.")],
  "verdict": [("इस कारण यह आवेदन मंज़ूर नहीं किया जाता।", "For this reason the application is not approved.")],
  "partial": [("बचा हुआ शुल्क आपको स्वयं देना होगा।", "You will have to pay the remaining charge yourself.")],
  "decoy": [("documents_not_submitted", "आपकी फ़ाइल पूरी है।", "Your file is complete."), ("policy_not_in_force", "किश्तें समय पर जमा हुई हैं।", "The instalments were paid on time."), ("excluded_by_clause", "कोई भी स्थायी अपवाद यहाँ लागू नहीं होता।", "None of the permanent exceptions applies here.")],
  "closing": [("अधिक जानकारी के लिए हमारे शाखा कार्यालय से संपर्क करें।", "Please contact our branch office for more information.")],
  "summary": [("सूचना: यह आपके दावे पर अंतिम उत्तर है; पूरा विवरण अंग्रेज़ी भाग में है।", "Notice: this is the final reply on your claim; full details are in the English part.")]}}}

LABELS = {
 "en": {"train": {"policy": ["Policy No.", "Policy Number"], "claim": ["Claim No.", "CCN"], "amount": ["Amount claimed", "Claim amount"], "adm": ["Admission", "DOA"], "dis": ["Discharge", "DOD"], "dx": ["Diagnosis", "Ailment"], "start": ["Policy start date", "Insured since"], "type": ["Claim type"], "patient": ["Patient"], "hosp": ["Hospital"]},
        "test": {"policy": ["Certificate/Policy ref", "Pol. #"], "claim": ["Our file", "Intimation no."], "amount": ["Bill submitted for", "Sum sought"], "adm": ["In-patient from", "Date admitted"], "dis": ["Until", "Date discharged"], "dx": ["Treated for", "Illness"], "start": ["Risk commenced", "First enrolled"], "type": ["Nature of request"], "patient": ["Insured person"], "hosp": ["Provider"]}},
 "ta": {s: {"policy": ["பாலிசி எண்"], "claim": ["கோரிக்கை எண்"], "amount": ["கோரிய தொகை"], "adm": ["அனுமதி தேதி"], "dis": ["டிஸ்சார்ஜ் தேதி"], "dx": ["நோய்"], "start": ["பாலிசி தொடக்க தேதி"], "type": ["கோரிக்கை வகை"], "patient": ["நோயாளி"], "hosp": ["மருத்துவமனை"]} for s in ("train", "test")},
 "hi": {s: {"policy": ["पॉलिसी संख्या"], "claim": ["दावा संख्या"], "amount": ["दावा राशि"], "adm": ["भर्ती की तारीख"], "dis": ["छुट्टी की तारीख"], "dx": ["बीमारी"], "start": ["पॉलिसी आरंभ तिथि"], "type": ["दावे का प्रकार"], "patient": ["मरीज़"], "hosp": ["अस्पताल"]} for s in ("train", "test")}}
LABEL_MEANING = {"policy": "Policy number", "claim": "Claim number", "amount": "Amount claimed", "adm": "Admission date", "dis": "Discharge date", "dx": "Illness", "start": "Policy start date", "type": "Claim type", "patient": "Patient", "hosp": "Hospital"}
TYPE_WORDS = {
 "en": {"train": {"cashless": ["cashless pre-authorisation", "cashless request"], "reimbursement": ["reimbursement", "reimbursement claim"], "partial_settlement": ["part settlement"]},
        "test": {"cashless": ["cashless facility at the hospital"], "reimbursement": ["repayment of bills already paid by you (reimbursement)"], "partial_settlement": ["partly settled"]}},
 "ta": {s: {"cashless": ["ரொக்கமில்லா அனுமதி (cashless)"], "reimbursement": ["செலவுத் தொகை திரும்பப் பெறுதல் (reimbursement)"], "partial_settlement": ["பகுதி தீர்வு (part settlement)"]} for s in ("train", "test")},
 "hi": {s: {"cashless": ["कैशलेस मंज़ूरी (cashless)"], "reimbursement": ["खर्च की वापसी (reimbursement)"], "partial_settlement": ["आंशिक भुगतान (part settlement)"]} for s in ("train", "test")}}
