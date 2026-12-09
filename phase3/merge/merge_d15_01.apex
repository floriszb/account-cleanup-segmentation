Map<Id,Id> m=new Map<Id,Id>{'001bV000015YHuvQAG'=>'001bV000015aBglQAE','001bV000015YHvbQAG'=>'001bV000015aNuDQAU','001bV000015ZwE7QAK'=>'001bV000015aO0HQAU','001bV000015ZwENQA0'=>'001bV000015YHvaQAG','001bV000015a9XtQAI'=>'001bV000015YHvUQAW','001bV000015a9XuQAI'=>'001bV000015YHvWQAW','001bV000015aBgcQAE'=>'001bV000015aFnDQAU','001bV000015aBh5QAE'=>'001bV000015YHvCQAW','001bV000015aBxIQAU'=>'001bV000015a1hgQAA','001bV000015aBxbQAE'=>'001bV000015aO4QQAU','001bV000015aFnFQAU'=>'001bV000017GdCmQAK','001bV000015aFnlQAE'=>'001bV000015aO0CQAU','001bV000015aFznQAE'=>'001bV000017GdbEQAS','001bV000015aG1DQAU'=>'001bV000015ZxAbQAK','001bV000015aKBVQA2'=>'001bV000015aOArQAM','001bV000015aKBXQA2'=>'001bV000015aKBWQA2','001bV000015aKBZQA2'=>'001bV000015aKC2QAM','001bV000015aKBcQAM'=>'001bV000015aBgsQAE','001bV000015aKBiQAM'=>'001bV000015aKBfQAM','001bV000015aKBqQAM'=>'001bV000015YHuyQAG'};
Set<Id> ids=new Set<Id>(m.keySet());ids.addAll(m.values());
List<AccountContactRelation> acrs=[SELECT Id,AccountId,ContactId,IsDirect FROM AccountContactRelation WHERE AccountId IN :ids];
Map<Id,Account> a=new Map<Id,Account>([SELECT Id,Website,BillingCountry,AnnualRevenue,Revenue_Data_Source__c,Lyric_Industry__c,Lyric_Sub_Industry__c,ParentId FROM Account WHERE Id IN :ids]);
for(Id l:m.keySet()){Account s=a.get(m.get(l));Account x=a.get(l);if(s==null||x==null)continue;
if(s.Website==null)s.Website=x.Website;if(s.BillingCountry==null)s.BillingCountry=x.BillingCountry;
if((s.AnnualRevenue==null||s.Revenue_Data_Source__c==null)&&x.Revenue_Data_Source__c!=null&&x.AnnualRevenue!=null){s.AnnualRevenue=x.AnnualRevenue;s.Revenue_Data_Source__c=x.Revenue_Data_Source__c;}
else if(s.AnnualRevenue==null&&x.AnnualRevenue!=null)s.AnnualRevenue=x.AnnualRevenue;
if(s.Lyric_Industry__c==null&&x.Lyric_Industry__c!=null){s.Lyric_Industry__c=x.Lyric_Industry__c;s.Lyric_Sub_Industry__c=x.Lyric_Sub_Industry__c;}
if(s.ParentId==null&&x.ParentId!=null&&x.ParentId!=s.Id)s.ParentId=x.ParentId;
Map<Id,List<AccountContactRelation>> bc=new Map<Id,List<AccountContactRelation>>();
for(AccountContactRelation r:acrs){if(r.AccountId==s.Id||r.AccountId==l){if(!bc.containsKey(r.ContactId))bc.put(r.ContactId,new List<AccountContactRelation>());bc.get(r.ContactId).add(r);}}
List<AccountContactRelation> del=new List<AccountContactRelation>();
for(List<AccountContactRelation> g:bc.values()){if(g.size()<2)continue;Boolean hasDirect=false;for(AccountContactRelation r:g)if(r.IsDirect)hasDirect=true;
for(AccountContactRelation r:g){if(!r.IsDirect&&(hasDirect||r.AccountId==l))del.add(r);}}
if(!del.isEmpty()){Database.delete(del,false);System.debug(LoggingLevel.ERROR,'ACRDEL|'+l+'|'+del.size());}
Database.MergeResult res=Database.merge(s,l,false);
System.debug(LoggingLevel.ERROR,'MERGE|'+l+'|'+m.get(l)+'|'+res.isSuccess()+'|'+(res.isSuccess()?'':res.getErrors()[0].getMessage()));}
