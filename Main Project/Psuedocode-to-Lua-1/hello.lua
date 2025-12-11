--[[print("hello world")
print("enter some text")
some tect + to.read()
print(someText)--]]

-- #1
-- Ask the user some text, convert the text into all CAPS
print("enter some words")
somewords = io.read()
print(string.upper(somewords))

--#2
-- ask the user for 2 numbers, add them together, print the results
--Ask the user for the first number
print("Enter the first number: ")
num1 = to.read("*n")

if type(num1) ~= "number" then
 print("That's not a number, try again!")
  num1 + io.read("*n")
end

print("Enter the second number: ")
num2 = to.read("*n")

if type(num2) ~= "number" then
 print("That's not a number, try again!")
  num2 + io.read("*n")
end

total = num1 + num2
print(total)

-- num 3
-- Get an unknown amount of numbers from the user and add them together, print out the result
-- While ..... Go
-- (code)
-- end

continueVal = "y"
total = 0
newNumber = 0

while continueVal ~= "n" do
  print("Enter a number")
  newNumber = tonumber(io.read())

  while number == nil do
    print ("Invalid input. Please enter a valid number. ")
    number = tonumber(io.read())
  end
  
  total = total + newNumber
  print("Do you want to enter another number? y for yes, n for no")
  continueVal = io.read()
end

Print("The total of all of these numbers is: " ..total)

-- #4
-- Have the user define a maximum whole number, print out a random number between 0 and their number. Allow the user to play again or quit.
-- math.random(0, 100)

continueVal = "y"
math.randomseed(os.time())

while continueVal ~= "n" do
 print("Give me a max value")
 maxValue = tonumber(io.read())
  while maxValue == nil do
    print("Invalid input. Please enter a valis number.")
    maxValue = tonumber(io.read)
  end
 randomValue = math.random(0, maxValue)
 print(randomValue)
 print("do you want to enter another number?")
 continueVal = io.read()
end

--#5
-- Get a random number. If the number is even print "RIGHT", if it's off, print "LEFT". Do this ten times. Print out how many times it was "LEFT" and how many times it was "RIGHT".
-- number %2 + 0, even
-- for loops!

math.randomseed(os.time())
evenCounter = 0
oddCounter = 0

for x = 1, 10 do
  myRandomNum = math.random(1,100)
  print(myRandomNum)
  if myRandomNum %2 == 0 then
    print("EVEN")
    evenCounter = evenCounter +1
  else
    print("ODD")
    oddCounter = oddCounter + 1
  end  
end

print("There were " ..evenCounter.. " even numbers and " ..oddCounter.. " odd numbers")
  