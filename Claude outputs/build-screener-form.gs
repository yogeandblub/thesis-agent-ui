/**
 * Builds the screener survey for the AI trading agent interviews as a Google Form,
 * with a linked response spreadsheet, in your own Google Drive.
 *
 * How to run:
 *   1. Go to https://script.google.com and click "New project".
 *   2. Delete the sample code, paste this whole file in, and click Save.
 *   3. Choose buildScreenerForm from the function menu and click Run.
 *   4. Approve the permissions Google asks for (it needs to create a form and a sheet).
 *   5. Open "Execution log" to find the links to edit and share the form.
 */
function buildScreenerForm() {
  var form = FormApp.create('AI and Investing: Short Survey');
  form.setDescription(
    "Hi, I'm Chris, a UX/UI master's student at NYIT. I'm researching how people think about " +
    "investing and about using AI to help with it. This survey takes about 2 minutes. " +
    "There are no right or wrong answers.\n\n" +
    "If you agree to an interview, your name and email are used only to contact you about it " +
    "and are deleted when the research ends."
  );
  form.setProgressBar(true);
  form.setCollectEmail(false);
  form.setConfirmationMessage(
    "Thanks for taking part. If you said yes to an interview and are selected, I'll email you to set up a time."
  );

  // Gate: adults only.
  var age = form.addMultipleChoiceItem()
    .setTitle('Are you 18 or older?')
    .setRequired(true);
  age.setChoices([
    age.createChoice('Yes', FormApp.PageNavigationType.CONTINUE),
    age.createChoice('No', FormApp.PageNavigationType.SUBMIT)
  ]);

  // Section 1: trading experience.
  form.addPageBreakItem().setTitle('Your investing');

  form.addMultipleChoiceItem()
    .setTitle('How long have you been investing or trading?')
    .setChoiceValues(["I haven't started yet", 'Less than 1 year', '1 to 3 years', 'More than 3 years'])
    .setRequired(true);

  form.addMultipleChoiceItem()
    .setTitle('How often do you make trades or changes to your investments?')
    .setChoiceValues(['Rarely or never', 'A few times a year', 'About once a month', 'Weekly or more'])
    .setRequired(true);

  form.addMultipleChoiceItem()
    .setTitle('Which best describes how you decide what to buy or sell?')
    .setChoiceValues([
      "I don't have a method yet",
      'I mostly follow tips, news, or friends',
      'I have a few personal rules',
      'I follow a defined strategy or routine every time'
    ])
    .setRequired(true);

  form.addCheckboxItem()
    .setTitle('Which investing apps have you used in the last 12 months?')
    .setChoiceValues(['Robinhood', 'Webull', 'Coinbase', 'Fidelity', 'Charles Schwab', 'Cash App Investing', 'None of these'])
    .showOtherOption(true)
    .setRequired(true);

  // Section 2: automation appetite.
  form.addPageBreakItem().setTitle('AI and automation');

  form.addScaleItem()
    .setTitle('How comfortable are you letting software take actions for you, rather than just giving suggestions?')
    .setBounds(1, 5)
    .setLabels('Not at all comfortable', 'Completely comfortable')
    .setRequired(true);

  form.addCheckboxItem()
    .setTitle('Which of these have you used? Select all that apply.')
    .setChoiceValues([
      'AI assistants (ChatGPT, Claude, Gemini, etc.)',
      'Work or coding automation (scripts, coding agents, Zapier, etc.)',
      'Recurring buys or auto-invest',
      'A robo-advisor (Betterment, Wealthfront, Robinhood Strategies, etc.)',
      'Trading bots or automated trading rules',
      'None of these'
    ])
    .setRequired(true);

  form.addMultipleChoiceItem()
    .setTitle('Would you consider letting an AI agent place trades for you, within limits you set?')
    .setChoiceValues([
      'Yes, I already do this',
      "Yes, I'd try it",
      'Maybe, depending on the controls',
      'No'
    ])
    .setRequired(true);

  // Section 3: interview opt-in.
  form.addPageBreakItem().setTitle('Interview');

  var optIn = form.addMultipleChoiceItem()
    .setTitle('Would you be willing to take part in a 30-minute remote interview if selected?')
    .setHelpText('Interviews happen over video call. Not everyone who says yes will be selected.')
    .setRequired(true);

  var contactPage = form.addPageBreakItem()
    .setTitle('Contact details')
    .setHelpText("Used only to contact you about the interview.");

  optIn.setChoices([
    optIn.createChoice('Yes', contactPage),
    optIn.createChoice('No', FormApp.PageNavigationType.SUBMIT)
  ]);

  form.addTextItem()
    .setTitle('First name')
    .setRequired(true);

  form.addTextItem()
    .setTitle('Email')
    .setValidation(FormApp.createTextValidation().requireTextIsEmail().build())
    .setRequired(true);

  form.addCheckboxItem()
    .setTitle('When are you usually free for a 30-minute call? (Eastern Time)')
    .setChoiceValues(['Weekday mornings', 'Weekday afternoons', 'Weekday evenings', 'Weekends'])
    .setRequired(true);

  // Linked response sheet.
  var sheet = SpreadsheetApp.create('AI and Investing: Short Survey (Responses)');
  form.setDestination(FormApp.DestinationType.SPREADSHEET, sheet.getId());
  SpreadsheetApp.flush();

  addScreeningTab(sheet.getId());

  Logger.log('Edit the form: ' + form.getEditUrl());
  Logger.log('Share this link: ' + form.getPublishedUrl());
  Logger.log('Responses sheet: ' + sheet.getUrl());
}

/**
 * Already ran buildScreenerForm before this tab existed?
 * Paste the responses sheet's ID (the long code in its URL between /d/ and /edit) below,
 * then run addScreeningTabToExistingSheet once.
 */
var EXISTING_RESPONSES_SHEET_ID = 'PASTE_SHEET_ID_HERE';

function addScreeningTabToExistingSheet() {
  addScreeningTab(EXISTING_RESPONSES_SHEET_ID);
}

/**
 * Adds a "Screening" tab that labels every respondent automatically:
 *   Reach out          fits a persona and agreed to an interview (green row)
 *   Backup             experienced but uses no automation, agreed to an interview (yellow row)
 *   Contacted          you ticked the Contacted box (blue row)
 *   Fits, no interview fits a persona but declined an interview (plain row)
 *   Screened out       under 18, would not use an AI agent, or comfort of 1 to 2 (gray text)
 */
function addScreeningTab(spreadsheetId) {
  var ss = SpreadsheetApp.openById(spreadsheetId);

  // Find the tab the form writes to.
  var responses = null;
  ss.getSheets().forEach(function (s) {
    if (!responses && s.getFormUrl()) responses = s;
  });
  if (!responses) responses = ss.getSheetByName('Form Responses 1');
  if (!responses) throw new Error('Could not find the form responses tab in this spreadsheet.');
  var R = "'" + responses.getName().replace(/'/g, "''") + "'!";

  // Use the blank default tab if there is one, otherwise add a new tab.
  var tab = ss.getSheetByName('Screening') || ss.getSheetByName('Sheet1') || ss.insertSheet('Screening');
  tab.clear();
  tab.clearConditionalFormatRules();
  tab.setName('Screening');
  ss.setActiveSheet(tab);
  ss.moveActiveSheet(1);

  tab.getRange('A1:M1').setValues([[
    'Status', 'Persona', 'First name', 'Email', 'Availability', 'Contacted',
    'Experience score (0-9)', 'Comfort (1-5)', 'Uses automation', 'Open to AI agent',
    'Interview opt-in', '18 or older', 'Submitted'
  ]]);

  // Pulled straight from the responses.
  var hasRow = 'IF(' + R + 'A2:A="",""';
  tab.getRange('M2').setFormula('=ARRAYFORMULA(' + hasRow + ',' + R + 'A2:A))');
  tab.getRange('L2').setFormula('=ARRAYFORMULA(' + hasRow + ',' + R + 'B2:B))');
  tab.getRange('K2').setFormula('=ARRAYFORMULA(' + hasRow + ',' + R + 'J2:J))');
  tab.getRange('J2').setFormula('=ARRAYFORMULA(' + hasRow + ',' + R + 'I2:I))');
  tab.getRange('H2').setFormula('=ARRAYFORMULA(' + hasRow + ',' + R + 'G2:G))');
  tab.getRange('C2').setFormula('=ARRAYFORMULA(' + hasRow + ',' + R + 'K2:K))');
  tab.getRange('D2').setFormula('=ARRAYFORMULA(' + hasRow + ',' + R + 'L2:L))');
  tab.getRange('E2').setFormula('=ARRAYFORMULA(' + hasRow + ',' + R + 'M2:M))');

  // Uses automation: work or coding automation, recurring buys, or trading bots.
  tab.getRange('I2').setFormula(
    '=ARRAYFORMULA(' + hasRow + ',IF(REGEXMATCH(' + R + 'H2:H&"","Work or coding|Recurring buys|Trading bots"),"Yes","No")))'
  );

  // Experience score: each of the three experience questions scores 0 to 3, first option to last.
  tab.getRange('G2').setFormula(
    '=ARRAYFORMULA(IF(' + R + 'C2:C="","",' +
    '(MATCH(' + R + 'C2:C,{"I haven\'t started yet","Less than 1 year","1 to 3 years","More than 3 years"},0)-1)+' +
    '(MATCH(' + R + 'D2:D,{"Rarely or never","A few times a year","About once a month","Weekly or more"},0)-1)+' +
    '(MATCH(' + R + 'E2:E,{"I don\'t have a method yet","I mostly follow tips, news, or friends","I have a few personal rules","I follow a defined strategy or routine every time"},0)-1)))'
  );

  // Persona: screened out first, then Apprentice (0-4), Operator (5-9 with automation), Borderline (5-9 without).
  tab.getRange('B2').setFormula(
    '=ARRAYFORMULA(IF(M2:M="","",' +
    'IF((L2:L="No")+(J2:J="No")+(H2:H<=2),"Screened out",' +
    'IF(G2:G<=4,"Apprentice",IF(I2:I="Yes","Operator","Borderline")))))'
  );

  // Status: what to do next with this person.
  tab.getRange('A2').setFormula(
    '=ARRAYFORMULA(IF(M2:M="","",' +
    'IF(B2:B="Screened out","Screened out",' +
    'IF(K2:K<>"Yes","Fits, no interview",' +
    'IF(F2:F=TRUE,"Contacted",' +
    'IF(B2:B="Borderline","Backup","Reach out"))))))'
  );

  // Contacted: a checkbox you tick by hand.
  tab.getRange('F2:F300').insertCheckboxes();

  // Row colors by status.
  var rows = tab.getRange('A2:M300');
  var rules = [
    ['Reach out', '#d9ead3', null],
    ['Backup', '#fff2cc', null],
    ['Contacted', '#cfe2f3', null],
    ['Screened out', null, '#999999']
  ].map(function (r) {
    var b = SpreadsheetApp.newConditionalFormatRule()
      .whenFormulaSatisfied('=$A2="' + r[0] + '"')
      .setRanges([rows]);
    if (r[1]) b.setBackground(r[1]);
    if (r[2]) b.setFontColor(r[2]);
    return b.build();
  });
  tab.setConditionalFormatRules(rules);

  // Legend, to the right of the table.
  tab.getRange('O1:P6').setValues([
    ['Color', 'Meaning'],
    ['Green', 'Reach out: fits a persona, agreed to an interview'],
    ['Yellow', 'Backup: experienced, no automation, agreed to an interview'],
    ['Blue', 'Contacted: you ticked the Contacted box'],
    ['Plain', 'Fits a persona, declined an interview'],
    ['Gray text', 'Screened out: under 18, no to AI agents, or comfort 1-2']
  ]);
  tab.getRange('O2').setBackground('#d9ead3');
  tab.getRange('O3').setBackground('#fff2cc');
  tab.getRange('O4').setBackground('#cfe2f3');
  tab.getRange('O6').setFontColor('#999999');

  // Look.
  tab.getRange('A1:M1').setFontWeight('bold').setBackground('#f3f3f3').setWrap(true);
  tab.getRange('O1:P1').setFontWeight('bold').setBackground('#f3f3f3');
  tab.setFrozenRows(1);
  tab.setColumnWidth(1, 140);
  tab.setColumnWidth(2, 110);
  tab.setColumnWidth(4, 200);
  tab.setColumnWidth(5, 220);
  tab.setColumnWidth(16, 380);
}
