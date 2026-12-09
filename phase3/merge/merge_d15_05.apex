Map<Id,Id> m=new Map<Id,Id>{'001bV000018xZZcQAM'=>'001bV000018yInTQAU','001bV000018xc1lQAA'=>'001bV000018xVq7QAE','001bV000018xc1xQAA'=>'001bV000018yIt7QAE','001bV000018xi58QAA'=>'001bV000017GdYVQA0','001bV000018xiR3QAI'=>'001bV000018yOwZQAU','001bV000018xo0oQAA'=>'001bV000018yOwUQAU','001bV000018xo0uQAA'=>'001bV000018xo1LQAQ','001bV000018xo1YQAQ'=>'001bV000018yOnuQAE','001bV000018xoBpQAI'=>'001bV000018yExYQAU','001bV000018xv8vQAA'=>'001bV000018xv8wQAA','001bV000018y6qBQAQ'=>'001bV000018y6pgQAA','001bV000018y8zHQAQ'=>'001bV000018yJ1wQAE','001bV000018y8zQQAQ'=>'001bV000015aBwTQAU','001bV000018y8zfQAA'=>'001bV000018y8zgQAA','001bV000018yExXQAU'=>'001bV000018yOw7QAE','001bV000018yExaQAE'=>'001bV000018yHuDQAU','001bV000018yExpQAE'=>'001bV000018yOvoQAE','001bV000018yGySQAU'=>'001bV000018yJ0TQAU','001bV000018yGykQAE'=>'001bV000018xo0sQAA','001bV000018yHlgQAE'=>'001bV000018yOp5QAE'};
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
