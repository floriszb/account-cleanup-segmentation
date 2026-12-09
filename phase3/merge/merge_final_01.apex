Map<Id,Id> m=new Map<Id,Id>{'001bV000015aBgeQAE'=>'001bV000015aNvtQAE','001bV000015aBh4QAE'=>'001bV000015aNxIQAU','001bV000015aBw5QAE'=>'001bV00001HS4pbQAD','001bV000015aBwQQAU'=>'001bV000015aKCDQA2','001bV000015aFnhQAE'=>'001bV000015aNuGQAU','001bV000015aG0TQAU'=>'001bV000017FuehQAC','001bV000015aKBeQAM'=>'001bV000015YHuqQAG','001bV000015aNv8QAE'=>'001bV000015aBwzQAE','001bV000015aNvjQAE'=>'001bV000015aFnWQAU','001bV000015aNwXQAU'=>'001bV000015aNvtQAE','001bV000015aNwdQAE'=>'001bV000015aBx9QAE','001bV000015aNxRQAU'=>'001bV000015aNxTQAU','001bV000015aNzlQAE'=>'001bV000015aO8fQAE','001bV000015aRBiQAM'=>'001bV000015aO9XQAU','001bV000017Gd80QAC'=>'001bV000015YHwVQAW','001bV000017GdDHQA0'=>'001bV000015YHwMQAW','001bV000017GdfGQAS'=>'001bV000015aO5ZQAU','001bV000018xo16QAA'=>'001bV000015aKC0QAM','001bV000018xv8xQAA'=>'001bV000015aOEJQA2','001bV000018xv92QAA'=>'001bV000018yOwcQAE','001bV000018xv9RQAQ'=>'001bV000018xiQ3QAI','001bV000018y8ypQAA'=>'001bV000015aNuVQAU','001bV000018y8z4QAA'=>'001bV000017Gd7OQAS','001bV000018yGypQAE'=>'001bV000018yGzEQAU','001bV000018yHm0QAE'=>'001bV000018yOoNQAU','001bV000018yHmAQAU'=>'001bV000018yHm3QAE','001bV000018yHmHQAU'=>'001bV000017GUArQAO','001bV000018yHszQAE'=>'001bV000018yOq7QAE','001bV000018yHxyQAE'=>'001bV000018xiRAQAY','001bV000018yI3yQAE'=>'001bV000018yIEsQAM','001bV000018yIB1QAM'=>'001bV000018yIo4QAE','001bV000018yIBBQA2'=>'001bV000018yILuQAM'};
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
