// Reassign accounts owned by Gunther Martin and Richie Estrella to Floris Bakker.
// Approved by Floris on 9 Dec 2026 ("yes, all 85, contacts can move to Floris too").
// Run in Developer Console > Debug > Open Execute Anonymous Window.
// Rollback list: phase3/direct/rollback_20261209_owner_leavers.csv

Id FLORIS  = '005fn000006KeKPAA0';
Set<Id> LEAVERS = new Set<Id>{ '005bV00000QbZRLQA3',   // Gunther Martin
                               '005bV00000QbZ1SQAV' }; // Richie Estrella

// 1. Accounts (expected: 85)
List<Account> accts = [SELECT Id, OwnerId FROM Account WHERE OwnerId IN :LEAVERS];
System.debug('Accounts to move: ' + accts.size());
for (Account a : accts) a.OwnerId = FLORIS;
update accts;

// 2. Contacts on those accounts still owned by a leaver (approved: contacts may move to Floris)
Set<Id> acctIds = new Map<Id, Account>(accts).keySet();
List<Contact> cons = [SELECT Id, OwnerId FROM Contact
                      WHERE AccountId IN :acctIds AND OwnerId IN :LEAVERS];
System.debug('Contacts to move: ' + cons.size());
for (Contact c : cons) c.OwnerId = FLORIS;
update cons;

System.debug('Done. Accounts still owned by leavers: '
    + [SELECT COUNT() FROM Account WHERE OwnerId IN :LEAVERS]);
