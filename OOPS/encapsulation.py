# ----------------------------
# Encapsulation in Python
# ----------------------------

# 👉 Encapsulation = Binding data & methods together.
# 👉 It is mainly used to hide internal details and only expose what is necessary.


class Bank:
    def __init__(self, balance):
        # Private variable
        self.__balance = balance  

        # Protected variable
        self._age = 23  

    def deposit(self, amt):
        """Method to deposit money into balance"""
        self.__balance += amt

    def get_balance(self):
        """Public method to safely access balance"""
        return self.__balance


# ----------------------------
# Usage
# ----------------------------

bank = Bank(300)

# ✅ Protected variable (still accessible, but not recommended)
print(bank._age)  # 23

# ❌ Private variable (not directly accessible, but Python does not fully enforce it)
# print(bank.__balance)   # AttributeError
# 🚨 Still accessible using name mangling (not best practice)
print(bank._Bank__balance)  # 300

# ✅ Correct way: Use the public method
bank.deposit(100)
print(bank.get_balance())  # 400


# ----------------------------
# Access Modifiers in Python
# ----------------------------

# 1) Public    → No underscore, accessible from anywhere
#               Example: self.balance

# 2) Protected → Single underscore (_var)
#               Meaning: "For internal use only (class & subclasses)" 
#               Note: Python does NOT enforce this rule

# 3) Private   → Double underscore (__var)
#               Enforced by *name mangling*: _ClassName__var
#               Still accessible, but signals: "Don’t touch, internal use only!"


# ----------------------------
# Takeaway
# ----------------------------
# In Python, access modifiers are more about "developer intention"
# than strict enforcement. 
# Encapsulation is about exposing only what is necessary while
# hiding internal details.
