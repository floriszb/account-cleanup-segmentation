// Give contacts still owned by Gunther Martin or Richie Estrella to the owner of the contact's account,
// where that account owner is an active user other than the two leavers (expected: 85 contacts).
// Approved by Floris on 9 Dec 2026. Contacts with no account (7) are left alone.
// Run in Developer Console > Debug > Open Execute Anonymous Window.

Set<Id> LEAVERS = new Set<Id>{ '005bV00000QbZRLQA3',   // Gunther Martin
                               '005bV00000QbZ1SQAV' }; // Richie Estrella

List<Contact> cons = [SELECT Id, OwnerId, Account.OwnerId FROM Contact
                      WHERE OwnerId IN :LEAVERS
                        AND AccountId != null
                        AND Account.OwnerId NOT IN :LEAVERS
                        AND Account.Owner.IsActive = true];
System.debug('Contacts to move: ' + cons.size());

for (Contact c : cons) {
    System.debug('ROLLBACK,' + c.Id + ',' + c.OwnerId + ',' + c.Account.OwnerId);
    c.OwnerId = c.Account.OwnerId;
}
update cons;

System.debug('Done. Leaver-owned contacts left (should be the 7 without an account): '
    + [SELECT COUNT() FROM Contact WHERE OwnerId IN :LEAVERS]);
