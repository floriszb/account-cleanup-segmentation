Map<Id,Id> m=new Map<Id,Id>{'001bV000015YHwCQAW'=>'001bV00001VoZM9QAN','001bV000015aBgDQAU'=>'001bV000015aBweQAE','001bV000015aBgmQAE'=>'001bV000015aNvLQAU','001bV000015aBgsQAE'=>'001bV000015aO4QQAU','001bV000015aKBOQA2'=>'001bV000015YHukQAG','001bV000015aNvOQAU'=>'001bV000015a9YwQAI','001bV000015aNvPQAU'=>'001bV000015YHuiQAG','001bV000015aNvkQAE'=>'001bV000015aNw3QAE','001bV000015aNx5QAE'=>'001bV000015YHv5QAG','001bV000018xv9WQAQ'=>'001bV000015aNxEQAU','001bV000018y8zkQAA'=>'001bV000017FitZQAS','001bV000018yJ4hQAE'=>'001bV000015YHwKQAW','001bV000018yJ4sQAE'=>'001bV000015aKBbQAM','001bV000018yJ4tQAE'=>'001bV000015YHuwQAG','001bV000018yJ7gQAE'=>'001bV000018yJ8kQAE','001bV000018yJ8aQAE'=>'001bV000015aNvLQAU','001bV000018yJ8hQAE'=>'001bV00001VoZM1QAN','001bV000018yJ8mQAE'=>'001bV000015YHvIQAW','001bV000018yOqKQAU'=>'001bV000015aO74QAE','001bV000018yOx6QAE'=>'001bV000015aKC7QAM','001bV00001HS4pbQAD'=>'001bV000015aNvUQAU'};
Set<Id> ids=new Set<Id>(m.keySet());ids.addAll(m.values());
Map<Id,Account> a=new Map<Id,Account>([SELECT Id,Website,BillingCountry,AnnualRevenue,Revenue_Data_Source__c,Lyric_Industry__c,Lyric_Sub_Industry__c,ParentId FROM Account WHERE Id IN :ids]);
for(Id l:m.keySet()){Account s=a.get(m.get(l));Account x=a.get(l);if(s==null||x==null)continue;
if(s.Website==null)s.Website=x.Website;if(s.BillingCountry==null)s.BillingCountry=x.BillingCountry;
if((s.AnnualRevenue==null||s.Revenue_Data_Source__c==null)&&x.Revenue_Data_Source__c!=null&&x.AnnualRevenue!=null){s.AnnualRevenue=x.AnnualRevenue;s.Revenue_Data_Source__c=x.Revenue_Data_Source__c;}
else if(s.AnnualRevenue==null&&x.AnnualRevenue!=null)s.AnnualRevenue=x.AnnualRevenue;
if(s.Lyric_Industry__c==null&&x.Lyric_Industry__c!=null){s.Lyric_Industry__c=x.Lyric_Industry__c;s.Lyric_Sub_Industry__c=x.Lyric_Sub_Industry__c;}
if(s.ParentId==null&&x.ParentId!=null&&x.ParentId!=s.Id)s.ParentId=x.ParentId;
List<AccountContactRelation> acrs=[SELECT Id,AccountId,ContactId,IsDirect FROM AccountContactRelation WHERE AccountId=:s.Id OR AccountId=:l];
Map<Id,List<AccountContactRelation>> bc=new Map<Id,List<AccountContactRelation>>();
for(AccountContactRelation r:acrs){if(r.AccountId==s.Id||r.AccountId==l){if(!bc.containsKey(r.ContactId))bc.put(r.ContactId,new List<AccountContactRelation>());bc.get(r.ContactId).add(r);}}
List<AccountContactRelation> del=new List<AccountContactRelation>();
for(List<AccountContactRelation> g:bc.values()){if(g.size()<2)continue;Boolean hasDirect=false;for(AccountContactRelation r:g)if(r.IsDirect)hasDirect=true;
for(AccountContactRelation r:g){if(!r.IsDirect&&(hasDirect||r.AccountId==l))del.add(r);}}
if(!del.isEmpty()){Database.delete(del,false);System.debug(LoggingLevel.ERROR,'ACRDEL|'+l+'|'+del.size());}
Database.MergeResult res=Database.merge(s,l,false);
System.debug(LoggingLevel.ERROR,'MERGE|'+l+'|'+m.get(l)+'|'+res.isSuccess()+'|'+(res.isSuccess()?'':res.getErrors()[0].getMessage()));}
