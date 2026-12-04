# Strategy__c v2: units inherit their parent's strategy (needs your OK)

**Why.** A unit such as Opel publishes no revenue of its own, so the right revenue on the Opel record is blank, not Stellantis's $203B. With today's formula, a blank revenue gives a blank strategy, and Opel would drop off the Surround lists. v2 lets a unit with no revenue take its parent's strategy.

**Change:** one wrapper around the current formula, nothing else.

```
IF(AND(OR(ISBLANK(AnnualRevenue), AnnualRevenue = 0), NOT(ISBLANK(ParentId))),
   Parent.Strategy__c,
   <current formula, unchanged>)
```

- It reads only one level up. A unit whose parent is itself a unit without revenue shows blank. Today 2 chains are like that.
- If the account itself is Out of ICP, the current formula still returns "Out of scope" when revenue is present. When revenue is blank and a parent exists, it follows the parent.
- The proposal files already show this result as "Surround (from parent)" and similar, so you can see the effect row by row before deciding.

Reply **"strategy v2 OK"** to update the field: a read-modify-write of `Account.Strategy__c`, followed by a read-back check.
