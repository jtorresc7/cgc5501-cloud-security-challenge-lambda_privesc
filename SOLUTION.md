# Task 1

First of all, I have to get Chris' profile access information so I use this command.

terraform output chris_access_key_id

Then, I check Chris' profile list roles and policies

aws iam list-roles --profile chris

aws iam list-attached-user-policies  --user-name chris-lambda_privesc --profile chris

He has one attach policy: "PolicyName": "chris-policy-lambda_privesc" so we know what Chris' profile can do:

iam:Get, iam:List, and sts:AssumeRole 

It means, Chris cannot do admin actions directly however he can discover and assume roles.
 
Now, I want to get the policy version

aws iam get-policy --policy-arn arn:aws:iam::545426309738:policy/chris-policy-lambda_privesc --profile chris

Default version is v1

So, I get the policy document to know if it's a possible entry point for privilege escalation

aws iam get-policy-version --policy-arn arn:aws:iam::545426309738:policy/chris-policy-lambda_privesc --version-id v1 --profile chris

we found sts:AssumeRole, consequently we can make a privilege escalation

I have to move from the low privilege to the high privilege so I se this command to assume my new role

aws sts assume-role   --role-arn arn:aws:iam::545426309738:role/lambdaManager-role-lambda_privesc --role-session-name privesc-session --profile chris 

I must export my temporary credentials which I create assumming my new role automatically

Then, I check my identity to know if my change is done

After, I use Lambda and PassRole to become an administrator runing a a Python code

next, we use the function zip over the python code so the Lamba is create. It makes attached the admin role and it{s ready for the escalation.

I execute the function to run the attack and I verify my proccess is succesful 

aws lambda invoke --function-name privesc-function   output.json
 

Reflection

This is an useful lab because I could learn how I can launch an attack  using one of the most common services on AWS, Lambda. During this proccess I could understan how a role can assume a high privilegie. It makes me understand how I can enhance my AWS environment restricting the option PassRole to use just in specific situations. Also I don't have to attach administrator access to a service role. Too, I must monitore Lambda from CloudTrail. 

This is a big security breach because you can create a Lambda, attcha an admin role, and become an administrator.







