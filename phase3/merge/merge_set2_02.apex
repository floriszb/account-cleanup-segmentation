Map<Id,Id> m=new Map<Id,Id>{'001bV000018yJ4mQAE'=>'001bV000018yHmJQAU','001bV000018yJ4nQAE'=>'001bV000015aKBpQAM','001bV000018yJ4vQAE'=>'001bV000015aNxIQAU','001bV000018yJ4xQAE'=>'001bV000015YHuqQAG','001bV000018yJ8SQAU'=>'001bV000015aNuWQAU','001bV000018yOwDQAU'=>'001bV000017Gd7yQAC','001bV000018yOwSQAU'=>'001bV000015aNuVQAU','001bV000018yOwvQAE'=>'001bV000015aRBDQA2','001bV000018yOx2QAE'=>'001bV000015aNu2QAE'};
Set<Id> ids=new Set<Id>(m.keySet());ids.addAll(m.values());
Map<Id,Account> a=new Map<Id,Account>([SELECT Id,Website,BillingCountry,AnnualRevenue,Revenue_Data_Source__c,Lyric_Industry__c,Lyric_Sub_Industry__c,ParentId FROM Account WHERE Id IN :ids]);
for(Id l:m.keySet()){Account s=a.get(m.get(l));Account x=a.get(l);if(s==null||x==null)continue;
if(s.Website==null)s.Website=x.Website;if(s.BillingCountry==null)s.BillingCountry=x.BillingCountry;
if((s.AnnualRevenue==null||s.Revenue_Data_Source__c==null)&&x.Revenue_Data_Source__c!=null&&x.AnnualRevenue!=null){s.AnnualRevenue=x.AnnualRevenue;s.Revenue_Data_Source__c=x.Revenue_Data_Source__c;}
else if(s.AnnualRevenue==null&&x.AnnualRevenue!=null)s.AnnualRevenue=x.AnnualRevenue;
if(s.Lyric_Industry__c==null&&x.Lyric_Industry__c!=null){s.Lyric_Industry__c=x.Lyric_Industry__c;s.Lyric_Sub_Industry__c=x.Lyric_Sub_Industry__c;}
if(s.ParentId==null&&x.ParentId!=null&&x.ParentId!=s.Id)s.ParentId=x.ParentId;
Database.MergeResult r=Database.merge(s,l,false);System.debug(LoggingLevel.ERROR,'MERGE|'+l+'|'+m.get(l)+'|'+r.isSuccess()+'|'+(r.isSuccess()?'':r.getErrors()[0].getMessage()));}
