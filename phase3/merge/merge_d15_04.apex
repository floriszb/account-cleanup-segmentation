Map<Id,Id> m=new Map<Id,Id>{'001bV000015aOEiQAM'=>'001bV000015aO7UQAU','001bV000015aRBaQAM'=>'001bV000015aO58QAE','001bV000017FisWQAS'=>'001bV000017FisYQAS','001bV000017FisaQAC'=>'001bV000015aBx7QAE','001bV000017Fzi1QAC'=>'001bV000015ZwERQA0','001bV000017G5rNQAS'=>'001bV000015aOE1QAM','001bV000017G5rvQAC'=>'001bV000017G5rhQAC','001bV000017GLW9QAO'=>'001bV000015aFzuQAE','001bV000017GN7nQAG'=>'001bV000015aG0ZQAU','001bV000017Gd8NQAS'=>'001bV000015aNxhQAE','001bV000017GdHPQA0'=>'001bV000015aBgSQAU','001bV000017GdUYQA0'=>'001bV000015ZxAAQA0','001bV000017GdViQAK'=>'001bV000018xWhaQAE','001bV000017GdYGQA0'=>'001bV000018yOpRQAU','001bV000017GdjBQAS'=>'001bV000015aNvLQAU','001bV000018R6IuQAK'=>'001bV000018yOnsQAE','001bV000018x6aYQAQ'=>'001bV00001SyAUhQAN','001bV000018xVqNQAU'=>'001bV000018yHxRQAU','001bV000018xWhhQAE'=>'001bV000018yIvzQAE','001bV000018xWhjQAE'=>'001bV000018yOwkQAE'};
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
