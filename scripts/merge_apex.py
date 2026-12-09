"""Generate anonymous Apex that merges loser->survivor pairs with Database.merge.
Before each merge, empty survivor fields are filled from the loser (allowed fields only);
researched revenue (Revenue_Data_Source__c set) on the loser wins over unresearched survivor revenue.
Usage: python3 scripts/merge_apex.py <pairs.json> <lo> <hi>   (pairs: {loserId: survivorId})"""
import json, sys
pairs = json.load(open(sys.argv[1])); lo, hi = int(sys.argv[2]), int(sys.argv[3])
items = sorted(pairs.items())[lo:hi]
m = ",".join(f"'{l}'=>'{s}'" for l, s in items)
apex = f"""Map<Id,Id> m=new Map<Id,Id>{{{m}}};
Set<Id> ids=new Set<Id>(m.keySet());ids.addAll(m.values());
Map<Id,Account> a=new Map<Id,Account>([SELECT Id,Website,BillingCountry,AnnualRevenue,Revenue_Data_Source__c,Lyric_Industry__c,Lyric_Sub_Industry__c,ParentId FROM Account WHERE Id IN :ids]);
for(Id l:m.keySet()){{Account s=a.get(m.get(l));Account x=a.get(l);if(s==null||x==null)continue;
if(s.Website==null)s.Website=x.Website;if(s.BillingCountry==null)s.BillingCountry=x.BillingCountry;
if((s.AnnualRevenue==null||s.Revenue_Data_Source__c==null)&&x.Revenue_Data_Source__c!=null&&x.AnnualRevenue!=null){{s.AnnualRevenue=x.AnnualRevenue;s.Revenue_Data_Source__c=x.Revenue_Data_Source__c;}}
else if(s.AnnualRevenue==null&&x.AnnualRevenue!=null)s.AnnualRevenue=x.AnnualRevenue;
if(s.Lyric_Industry__c==null&&x.Lyric_Industry__c!=null){{s.Lyric_Industry__c=x.Lyric_Industry__c;s.Lyric_Sub_Industry__c=x.Lyric_Sub_Industry__c;}}
if(s.ParentId==null&&x.ParentId!=null&&x.ParentId!=s.Id)s.ParentId=x.ParentId;
Database.merge(s,l,false);}}"""
print(apex)
