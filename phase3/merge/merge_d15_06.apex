Map<Id,Id> m=new Map<Id,Id>{'001bV000018yHm0QAE'=>'001bV000018yOoNQAU','001bV000018yHmAQAU'=>'001bV000018yHm3QAE','001bV000018yHszQAE'=>'001bV000018yOq7QAE','001bV000018yHxyQAE'=>'001bV000018xiRAQAY','001bV000018yI3yQAE'=>'001bV000018yIEsQAM','001bV000018yIB1QAM'=>'001bV000018yIo4QAE','001bV000018yIBBQA2'=>'001bV000018yILuQAM','001bV000018yINAQA2'=>'001bV00001QTpVwQAL','001bV000018yIPeQAM'=>'001bV000018xc24QAA','001bV000018yIRoQAM'=>'001bV000018yJ3PQAU','001bV000018yITEQA2'=>'001bV000018yIOVQA2','001bV000018yIXVQA2'=>'001bV000018y8z1QAA','001bV000018yIe2QAE'=>'001bV000018yIf9QAE','001bV000018yIgvQAE'=>'001bV000018yIfbQAE','001bV000018yIgxQAE'=>'001bV000018y6pxQAA','001bV000018yIheQAE'=>'001bV000018yIgaQAE','001bV000018yIiBQAU'=>'001bV000018xoD6QAI','001bV000018yIiKQAU'=>'001bV000018yIfRQAU','001bV000018yIjOQAU'=>'001bV000018y5r1QAA','001bV000018yIndQAE'=>'001bV000018yInjQAE'};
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
