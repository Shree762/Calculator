<?php
$a=10;
$b=20;

echo"Comparison Operators<br>";

echo "a==b : ".(($a==$b) ? "Yes" : "NO")."<br>";
echo "a!=b : ".(($a!=$b) ? "Yes" : "No")."<br>";
echo "a < b : ".(($a < $b) ? "Yes" : "No")."<br>";
echo "a > b : ".(($a > $b) ? "Yes" : "No"). "<br>";

$statement_1 = True;
$statement_2 = False;
echo " Logical Operators<br>";
echo "True AND False : " . (($statement_1&& $statement_2) ? "True" : "False"). "<br>";
echo " True OR False : " . (($statement_1|| $statement_2) ? "True" : "False")."<br>";
echo " True NOT  :" . (($statement_1) ? "True" : "False")."<br>";
?>