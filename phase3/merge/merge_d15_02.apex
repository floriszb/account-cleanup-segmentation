Map<Id,Id> m=new Map<Id,Id>{'001bV000015aKC6QAM'=>'001bV000015aNuDQAU','001bV000015aKCCQA2'=>'001bV000015YHv7QAG','001bV000015aKCqQAM'=>'001bV000015a9Z9QAI','001bV000015aNu4QAE'=>'001bV000015aKC0QAM','001bV000015aNvCQAU'=>'001bV000015aNvBQAU','001bV000015aNvRQAU'=>'001bV000015aBwkQAE','001bV000015aNvqQAE'=>'001bV000015aBwpQAE','001bV000015aNwhQAE'=>'001bV000015aO5RQAU','001bV000015aNx7QAE'=>'001bV00001DykEsQAJ','001bV000015aNyYQAU'=>'001bV000015aNyJQAU','001bV000015aNz7QAE'=>'001bV000015aNzpQAE','001bV000015aNzBQAU'=>'001bV000015aNzCQAU','001bV000015aNzJQAU'=>'001bV000015aNxZQAU','001bV000015aNzfQAE'=>'001bV000015aO8fQAE','001bV000015aNzlQAE'=>'001bV000015aO8fQAE','001bV000015aO0FQAU'=>'001bV000015aFmuQAE','001bV000015aO1CQAU'=>'001bV000015aOERQA2','001bV000015aO1GQAU'=>'001bV000015aO0UQAU','001bV000015aO1HQAU'=>'001bV000015aFmrQAE','001bV000015aO1VQAU'=>'001bV000015aNzEQAU'};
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
