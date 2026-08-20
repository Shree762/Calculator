<?php
$fruits=array();

$fruits[]="Apple";
$fruits[]="banana";
$fruits[]="mango";

array_push($fruits,"orange","grapes");

echo "Array Element:<br>";

foreach($fruits as $fruit)
{
echo $fruit. "<br>";
}
?>