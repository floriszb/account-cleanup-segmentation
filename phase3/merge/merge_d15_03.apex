Map<Id,Id> m=new Map<Id,Id>{'001bV000015aO3nQAE'=>'001bV000015ZxAmQAK','001bV000015aO47QAE'=>'001bV000015aO42QAE','001bV000015aO4BQAU'=>'001bV000017FisVQAS','001bV000015aO4mQAE'=>'001bV000015a9ZDQAY','001bV000015aO4yQAE'=>'001bV000015aO7JQAU','001bV000015aO5QQAU'=>'001bV000015YHvvQAG','001bV000015aO5rQAE'=>'001bV000015aO3lQAE','001bV000015aO62QAE'=>'001bV000015aO7OQAU','001bV000015aO64QAE'=>'001bV000015aBhQQAU','001bV000015aO7DQAU'=>'001bV000015ZxAQQA0','001bV000015aO80QAE'=>'001bV000015ZxAnQAK','001bV000015aO8kQAE'=>'001bV000015aO6RQAU','001bV000015aOAGQA2'=>'001bV000015aO9LQAU','001bV000015aOAKQA2'=>'001bV000015aOAJQA2','001bV000015aOAoQAM'=>'001bV000015ZxBAQA0','001bV000015aOBaQAM'=>'001bV000015aKBfQAM','001bV000015aOEHQA2'=>'001bV000015aNzvQAE','001bV000015aOEMQA2'=>'001bV000015aFnJQAU','001bV000015aOESQA2'=>'001bV000015aOETQA2','001bV000015aOEbQAM'=>'001bV000017GdUVQA0'};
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
