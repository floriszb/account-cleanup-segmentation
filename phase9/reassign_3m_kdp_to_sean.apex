// Move 3M and Keurig Dr Pepper account ownership to Sean Zonneveld (owns their open opps). Approved by Floris 10 Dec.
// Accounts only: contacts keep their current owner. Rollback: phase3/direct/rollback_20261210_kdp_3m.csv
Id sean = '005bV00000Q7mYnQAJ';
List<Account> accs = [SELECT Id, Name, OwnerId FROM Account WHERE Id IN ('001bV000015aNuHQAU','001bV000015aBx9QAE')];
for (Account a : accs) { a.OwnerId = sean; }
for (Database.SaveResult r : Database.update(accs, false)) {
    System.debug(LoggingLevel.ERROR, 'OWNER|' + r.getId() + '|' + r.isSuccess() + '|' + (r.isSuccess() ? '' : r.getErrors()[0].getMessage()));
}
