# Lab Report — Chapter 5: Hash Tables

*Complete both sections and commit this file with your code.*

## Test Results

*Paste your cache hit/miss output and your collision comparison.*

```555-1234
Not found
Allowed to vote
Already voted!
Allowed to vote
MISS
Contents of http://site.test/home
MISS
Contents of http://site.test/about
HIT
Contents of http://site.test/home
MISS
Contents of http://site.test/contact
HIT
Contents of http://site.test/home
10
20
None
0.6
6
3
8
4
```

## Reflection Questions

1. **Explain a hash table to someone who has never programmed.**
   - *Mailboxes in a lobby, or a coat check, both work. Say what the hash function corresponds to.*
   - A hash table is kind of like a coat check at a venue. The key is like the name on your coat ticket, and the value is the coat itself. The hash function takes the key and uses it to decide where the value should be stored. For example, it might calculate that your key belongs in slot #4. If two keys end up in the same slot, that's called a collision. The hash table can still store both items there and then use the keys to find the correct one.

2. **Chapter 5 says lookups are fast "on average." When is that not true, and what makes it go wrong?**
   - Hash tables are usually fast because they can go directly to the location where an item is stored. However, lookups can become slower when too many keys end up in the same bucket. This can happen if the hash function is not very good or if the table becomes too full. For example, if many different keys are mapped to the same bucket, the computer may have to check several items before finding the one it needs. In a bad case, the lookup can go from about constant time to linear time.

3. **Your page cache avoided repeating expensive work. Where have you seen caching in software you use?**
   - Caching is used in many of our apps and devices to make things load faster. For example, web browsers save things like images and website files on our device so they don't have to download everything again when we visit the same site. Streaming apps can also temporarily store our data locally so content doesn't have to be loaded from the internet every time. Also our phone keyboard is another example because it can remember the words we often use and suggest them as we type.
