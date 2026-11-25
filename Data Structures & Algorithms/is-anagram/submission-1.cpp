#include <map>
class Solution {
public:
    bool isAnagram(string s, string t) {
        int n = s.size();
        int m = t.size();
        map<char, int> d1;
        map<char, int> d2;

        for (int i = 0; i < n; i++) {
            d1[s[i]]++;
        }
        for (int i = 0; i < m; i++) {
            d2[t[i]]++;
        }
        return d1 == d2;
    }
};