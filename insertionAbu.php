<?php

$colors=["Red","Green","Blue"];

$colors[3]="Yellow";
$colors[4]="Black";

echo "Array Element:<br>";

for ($i=0;$i<count($colors);$i++)
{
echo$colors[$i]."<br>";
}
?>