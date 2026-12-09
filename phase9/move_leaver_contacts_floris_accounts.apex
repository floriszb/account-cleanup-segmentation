// Move contacts still owned by Gunther Martin or Richie Estrella to Floris Bakker,
// ONLY where the contact's account is owned by Floris Bakker (expected: 137 contacts).
// Approved by Floris on 9 Dec 2026. Contacts on other reps' accounts and contacts with no account are left alone.
// Run in Developer Console > Debug > Open Execute Anonymous Window.

Id FLORIS  = '005fn000006KeKPAA0';
Set<Id> LEAVERS = new Set<Id>{ '005bV00000QbZRLQA3',   // Gunther Martin
                               '005bV00000QbZ1SQAV' }; // Richie Estrella

List<Contact> cons = [SELECT Id, OwnerId FROM Contact
                      WHERE OwnerId IN :LEAVERS AND Account.OwnerId = :FLORIS];
System.debug('Contacts to move: ' + cons.size());

// Rollback list in the debug log: contact Id and previous owner
for (Contact c : cons) {
    System.debug('ROLLBACK,' + c.Id + ',' + c.OwnerId);
    c.OwnerId = FLORIS;
}
update cons;

System.debug('Done. Leaver-owned contacts left on Floris accounts: '
    + [SELECT COUNT() FROM Contact WHERE OwnerId IN :LEAVERS AND Account.OwnerId = :FLORIS]);
