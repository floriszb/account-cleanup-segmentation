// Move the last 7 contacts owned by Gunther Martin or Richie Estrella (all without an account) to Floris Bakker.
// Approved by Floris on 9 Dec 2026. Run in Developer Console > Debug > Open Execute Anonymous Window.

Id FLORIS  = '005fn000006KeKPAA0';
Set<Id> LEAVERS = new Set<Id>{ '005bV00000QbZRLQA3', '005bV00000QbZ1SQAV' };

List<Contact> cons = [SELECT Id, OwnerId FROM Contact WHERE OwnerId IN :LEAVERS];
System.debug('Contacts to move: ' + cons.size());   // expected 7
for (Contact c : cons) {
    System.debug('ROLLBACK,' + c.Id + ',' + c.OwnerId);
    c.OwnerId = FLORIS;
}
update cons;
System.debug('Done. Contacts still owned by leavers: ' + [SELECT COUNT() FROM Contact WHERE OwnerId IN :LEAVERS]);
